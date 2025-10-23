from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import editais

app = FastAPI(
    title="Radar de Editais API",
    version="1.0",
    description="API para coleta e listagem de editais do PNCP"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(editais.router, prefix="/api/editais", tags=["Editais"])

@app.get("/")
def root():
    return {"status": "ok", "message": "Radar de Editais API ativa!"}
