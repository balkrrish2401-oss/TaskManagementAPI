from fastapi import FastAPI

from routers import auth, tasks, admin, users


app = FastAPI()
app.include_router(auth.router)
app.include_router(tasks.router)

app.include_router(admin.router)

app.include_router(users.router)

