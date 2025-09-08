from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from schemas import UserCreate, UserUpdate
from utils.validators import check_unique_user
from exceptions.exception_handler import NotFoundException


async def create_user(db: AsyncSession, user: UserCreate):
    await check_unique_user(db, user.email, user.mobile_number)

    query = text("""
        INSERT INTO users (name, email, mobile_number, role, is_active)
        VALUES (:name, :email, :mobile_number, :role, :is_active)
        RETURNING id, name, email, mobile_number, role, is_active
    """)
    result = await db.execute(query, user.dict())
    await db.commit()
    row = result.fetchone()
    return dict(row._mapping)


async def get_users(db: AsyncSession, skip: int = 0, limit: int = 10):
    query = text("""
        SELECT id, name, email, mobile_number, role, is_active
        FROM users
        WHERE is_active = TRUE
        ORDER BY id
        OFFSET :skip LIMIT :limit
    """)
    result = await db.execute(query, {"skip": skip, "limit": limit})
    return [dict(row._mapping) for row in result.fetchall()]


async def get_user_by_id(db: AsyncSession, user_id: int):
    query = text("""
        SELECT id, name, email, mobile_number, role, is_active
        FROM users
        WHERE id = :user_id AND is_active = TRUE
    """)
    result = await db.execute(query, {"user_id": user_id})
    row = result.fetchone()
    if not row:
        raise NotFoundException("User not found")
    return dict(row._mapping)


async def update_user(db: AsyncSession, user_id: int, user_data: UserUpdate):
    fields = {k: v for k, v in user_data.dict(exclude_unset=True).items()}
    if not fields:
        raise NotFoundException("User not found")

    set_clause = ", ".join([f"{key} = :{key}" for key in fields.keys()])
    fields["user_id"] = user_id

    query = text(f"""
        UPDATE users
        SET {set_clause}
        WHERE id = :user_id AND is_active = TRUE
        RETURNING id, name, email, mobile_number, role, is_active
    """)
    result = await db.execute(query, fields)
    await db.commit()
    row = result.fetchone()
    if not row:
        raise NotFoundException("User not found")
    return dict(row._mapping)



async def delete_user(db: AsyncSession, user_id: int):
    """Soft delete: mark is_active = FALSE."""
    query = text("""
        UPDATE users
        SET is_active = FALSE
        WHERE id = :user_id AND is_active = TRUE
        RETURNING id, name, email, mobile_number, role, is_active
    """)
    result = await db.execute(query, {"user_id": user_id})
    await db.commit()
    row = result.fetchone()
    if not row:
        raise NotFoundException("User not found.")
    return dict(row._mapping)
