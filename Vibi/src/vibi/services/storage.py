"""Storage abstraction for uploaded images.

The app talks to a ``Storage`` protocol so the implementation can be swapped
(e.g. for an S3/R2 backend in a later phase) without touching the rest of the
code. For Fase 1 we use ``LocalStorage`` which writes to disk and serves files
via FastAPI's ``StaticFiles`` mounted at ``/uploads``.
"""

from typing import Protocol

from fastapi import UploadFile

from ..core.config import settings

# Map allowed MIME types to file extensions.
_EXT_BY_TYPE = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
}


class Storage(Protocol):
    async def save(self, file: UploadFile, subdir: str = "") -> str:
        """Persist ``file`` and return its public URL path (e.g. ``/uploads/x.jpg``)."""
        ...

    def delete(self, url: str) -> None:
        """Remove the file backing ``url`` if it exists."""
        ...


class LocalStorage:
    def __init__(self, base_dir: str, public_prefix: str = "/uploads") -> None:
        from pathlib import Path

        self._Path = Path
        self.base_dir = self._Path(base_dir)
        self.public_prefix = public_prefix.rstrip("/")

    async def save(self, file: UploadFile, subdir: str = "") -> str:
        content_type = (file.content_type or "").lower()
        if content_type not in settings.ALLOWED_IMAGE_TYPES:
            raise _storage_error(400, "Unsupported image type. Use JPEG, PNG or WebP.")

        data = await file.read()
        if len(data) == 0:
            raise _storage_error(400, "Empty file.")
        if len(data) > settings.MAX_UPLOAD_SIZE_BYTES:
            raise _storage_error(413, "Image too large (max 5 MB).")

        ext = _EXT_BY_TYPE.get(content_type, ".img")
        import uuid

        filename = f"{uuid.uuid4().hex}{ext}"
        target_dir = self.base_dir / subdir if subdir else self.base_dir
        target_dir.mkdir(parents=True, exist_ok=True)
        (target_dir / filename).write_bytes(data)

        rel = f"{subdir}/{filename}" if subdir else filename
        return f"{self.public_prefix}/{rel}"

    def delete(self, url: str) -> None:
        if not url:
            return
        prefix = self.public_prefix + "/"
        if not url.startswith(prefix):
            return
        rel = url[len(prefix):]
        path = self.base_dir / rel
        try:
            if path.is_file():
                path.unlink()
        except OSError:
            # Best-effort cleanup; don't fail the request.
            pass


def _storage_error(status_code: int, detail: str):
    from fastapi import HTTPException

    return HTTPException(status_code=status_code, detail=detail)


# Module-level instance reused across requests.
storage = LocalStorage(base_dir=settings.UPLOAD_DIR, public_prefix="/uploads")


def get_storage() -> Storage:
    """FastAPI dependency that returns the application storage backend."""
    return storage
