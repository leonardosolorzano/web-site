"""
Endpoints de la API REST de autenticación: registro y login.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from blog_fastapi.core.security import create_access_token
from blog_fastapi.crud.user import authenticate_user, create_user, get_user_by_email
from blog_fastapi.database import get_db
from blog_fastapi.schemas.token import Token
from blog_fastapi.schemas.user import UserCreate, UserOut

# APIRouter agrupa endpoints relacionados; luego se monta con un prefijo
# (aquí el router se incluye bajo "/api", entonces queda "/api/auth/...".
router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=UserOut,
    status_code=status.HTTP_201_CREATED,  # 201 = "recurso creado" (más preciso que 200).
)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    """
    Registra un usuario nuevo.

    - Recibe UserCreate (email, full_name, password) validado por Pydantic.
    - FastAPI llama automáticamente a Depends(get_db), que entrega una sesión
      ya abierta (y la cierra sola al terminar).
    """
    # Verificamos que no exista ya un usuario con ese email.
    existing_user = get_user_by_email(db, email=user_in.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A user with that email is already registered",
        )

    return create_user(db, user_in)


@router.post("/login", response_model=Token)
def login(
    # OAuth2PasswordRequestForm es el estándar OAuth2 para login: espera un
    # formulario (form-data, no JSON) con "username" y "password".
    # Usamos el email COMO "username".
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    """
    Login estándar OAuth2.

    El cliente envía un form-data con:
      username=<email>
      password=<password>

    Devuelve un token JWT que debe enviarse después como:
      Authorization: Bearer <token>
    """
    user = authenticate_user(db, email=form_data.username, password=form_data.password)
    if not user:
        # 401 para cualquier credencial inválida (no revelamos cuál falló).
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")

    # Crea el token usando el email como "sub" (identificador del usuario).
    access_token = create_access_token(subject=user.email)
    return Token(access_token=access_token)
