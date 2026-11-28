"""
Endpoints de autenticación: registro de usuarios nuevos y login.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.core.security import create_access_token
from app.crud.user import authenticate_user, create_user, get_user_by_email
from app.db.database import get_db
from app.schemas.token import Token
from app.schemas.user import UserCreate, UserOut

# APIRouter agrupa endpoints relacionados. Luego este router se "monta"
# en la app principal (ver app/main.py) con un prefijo como "/api/auth".
router = APIRouter(prefix="/auth", tags=["Autenticación"])


@router.post(
    "/register",
    response_model=UserOut,  # Define qué forma tendrá la respuesta JSON.
    status_code=status.HTTP_201_CREATED,  # 201 = "recurso creado" (más correcto que 200).
)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    """
    Registra un usuario nuevo.

    - Recibe UserCreate (email, full_name, password) validado por Pydantic.
    - FastAPI llama automáticamente a Depends(get_db), que nos entrega una
      sesión de base de datos ya abierta (y la cierra sola al terminar).
    """
    # Verificamos que no exista ya un usuario con ese email.
    existing_user = get_user_by_email(db, email=user_in.email)
    if existing_user:
        # HTTPException interrumpe la ejecución y responde con ese código/mensaje.
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ya existe un usuario registrado con ese email",
        )

    new_user = create_user(db, user_in)
    # FastAPI convierte automáticamente "new_user" (objeto SQLAlchemy) al
    # schema UserOut gracias a response_model + from_attributes=True.
    return new_user


@router.post("/login", response_model=Token)
def login(
    # OAuth2PasswordRequestForm es el schema estándar de OAuth2 para login:
    # espera un formulario (no JSON) con campos "username" y "password".
    # Nosotros usamos el email COMO "username".
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    """
    Login estándar OAuth2. El cliente debe enviar un form-data con:
      username=<email>
      password=<password>

    Devuelve un token JWT que el cliente deberá enviar en las siguientes
    peticiones como header: Authorization: Bearer <token>
    """
    user = authenticate_user(db, email=form_data.username, password=form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Usuario inactivo")

    # Creamos el token usando el email del usuario como "sub" (identificador).
    access_token = create_access_token(subject=user.email)
    return Token(access_token=access_token)
