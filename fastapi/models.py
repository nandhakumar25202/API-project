from database import get_connection

#create users
async def create_user(name, email, password):
    conn = await get_connection()
    await conn.execute("INSERT INTO users (name, email, password) VALUES ($1, $2, $3)", name, email, password)
    await conn.close()

#get users
async def get_user(email,password):
    conn = await get_connection()
    user = await conn.fetchrow("SELECT * FROM users WHERE email = $1 AND password = $2", email, password)
    await conn.close()
    return user