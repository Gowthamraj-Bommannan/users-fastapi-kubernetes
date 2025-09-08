from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from exceptions.exception_handler import AlreadyExistsException


async def check_unique_user(db: AsyncSession, email: str, mobile_number: str):
    """Check uniqueness only among active users."""
    query = text("""
        SELECT id FROM users
        WHERE (email = :email OR mobile_number = :mobile_number)
        AND is_active = TRUE
        LIMIT 1
    """)
    result = await db.execute(query, {"email": email, "mobile_number": mobile_number})
    if result.fetchone():
        raise AlreadyExistsException("Email or Mobile Number already exists for an active user")
