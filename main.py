import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import models
from database import engine
from auth import router as auth_router
from workspaces import router as workspace_router
from tasks import router as tasks_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Workspace API")

origins = [
    o.strip()
    for o in os.getenv(
        "ALLOWED_ORIGINS", "http://localhost:5173,http://localhost:3000"
    ).split(",")
    if o.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(auth_router)
app.include_router(workspace_router)
app.include_router(tasks_router)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/app", response_class=HTMLResponse)
def serve_ui():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()