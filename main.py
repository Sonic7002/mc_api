from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import server, user, health
import os
from app.db.base import Base
from app.db.session import engine

app = FastAPI(title="MC API")
Base.metadata.create_all(bind=engine)
origins = os.getenv("ALLOWED_ORIGINS", "*")
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

app.include_router(user.router, prefix="/api/v1")
app.include_router(server.router, prefix="/api/v1")
app.include_router(health.router, prefix="/api/v1")