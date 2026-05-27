from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from models import create_user, get_user
from database import get_connection
from starlette.middleware.sessions import SessionMiddleware
app= FastAPI()
templates = Jinja2Templates(directory="pages")
app.mount("/static", StaticFiles(directory="static"), name="static")
app.add_middleware(SessionMiddleware, secret_key="123456")

#pages views
# login page
@app.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(request, "login.html")

#register page
@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    return templates.TemplateResponse(request, "register.html")

# dashboard page
@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request):
    user = request.session.get("user")
    if not user:
        return RedirectResponse("/", status_code=303)
    
    return templates.TemplateResponse(request, "dashboard.html")


# register logic
@app.post("/register")
async def register(name: str = Form(...), email: str = Form(...), password: str = Form(...)):
    try:
        await create_user(name, email, password)
        return RedirectResponse("/?success=Account created", status_code=303)

    except Exception:
        return RedirectResponse("/register?error=Email already exists", status_code=303)

# login logic
@app.post("/login")
async def login_user(request: Request, email: str = Form(...), password: str = Form(...)):
    
    user = await get_user(email, password)

    if user:
        request.session["user"] = email
        return RedirectResponse("/dashboard", status_code=303)

    return RedirectResponse("/?error=Invalid login", status_code=303)


@app.get("/users")
async def all_users():
    conn = await get_connection()
    users = await conn.fetch("SELECT id, name, email FROM users")
    await conn.close()
    return users

@app.get("/logout")
async def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/", status_code=303)