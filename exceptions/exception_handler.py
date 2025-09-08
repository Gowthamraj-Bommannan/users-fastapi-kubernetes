from fastapi import Request, status
from fastapi.responses import JSONResponse


# ---------- Custom Exceptions ----------

class AlreadyExistsException(Exception):
    def __init__(self, detail: str = "Resource already exists"):
        self.detail = detail


class NotFoundException(Exception):
    def __init__(self, detail: str = "Resource not found"):
        self.detail = detail


# ---------- Exception Handlers ----------

def add_exception_handlers(app):
    @app.exception_handler(AlreadyExistsException)
    async def already_exists_handler(request: Request, exc: AlreadyExistsException):
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"error": exc.detail},
        )

    @app.exception_handler(NotFoundException)
    async def not_found_handler(request: Request, exc: NotFoundException):
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"error": exc.detail},
        )
