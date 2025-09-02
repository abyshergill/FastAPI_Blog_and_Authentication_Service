from fastapi import FastAPI
from .database import engine, Base
from .routers import user, authentication, blog


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Authentication Service",
    description="A complete authentication service with JWT tokens and password management",
    version="1.0.0"
)

app.include_router(authentication.router)
app.include_router(user.router)
app.include_router(blog.router)




