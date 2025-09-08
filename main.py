from fastapi import FastAPI
from routers import user_router
from database import Base, engine
from exceptions.exception_handler import add_exception_handlers
from models import User

app = FastAPI(title="Async User CRUD API")

# Register exception handlers
add_exception_handlers(app)

# Register routers
app.include_router(user_router.router)

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)