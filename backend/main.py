import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
frontend_path = os.path.join(BASE_DIR, "../frontend/dist")

app.mount("/", StaticFiles(directory=frontend_path, html=True), name="next-static")

