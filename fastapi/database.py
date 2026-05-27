import asyncpg

DATABASE_URL= "postgresql://postgres:root@localhost/fastapi"

async def get_connection():
    conn = await asyncpg.connect(DATABASE_URL)
    return conn