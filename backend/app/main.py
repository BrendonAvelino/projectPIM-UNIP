from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from datetime import datetime
import uuid

from app.auth import authenticate_user, get_current_user, UserPublic
from fastapi.middleware.cors import CORSMiddleware  # 👈 importa o middleware

app = FastAPI(title="PIM Clinical & Production API", version="1.1")

# 👇 adiciona o middleware para permitir o front acessar o back
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # libera só o front
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simples dicionário em memória para armazenar estudos
STUDIES = {}

class Study(BaseModel):
    id: str = None
    title: str
    description: str

@app.post("/studies/", response_model=Study, status_code=status.HTTP_201_CREATED)
async def create_study(study: Study):
    user = get_current_user()  # usuário mockado
    study.id = str(uuid.uuid4())
    STUDIES[study.id] = study.dict()
    return study

@app.get("/studies/{study_id}", response_model=Study)
async def get_study(study_id: str):
    user = get_current_user()
    if study_id not in STUDIES:
        raise HTTPException(status_code=404, detail="Study not found")
    return STUDIES[study_id]

@app.get("/audit/")
async def get_audit():
    user = get_current_user()
    return {"count": 0, "entries": []}  # ledger removido para simplificar

@app.get("/health/")
async def health():
    return {"status": "ok", "time": datetime.utcnow().isoformat() + "Z"}
