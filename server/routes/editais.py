from fastapi import APIRouter, Query
from services.pncp_service import buscar_editais

router = APIRouter()

@router.get("/")
def listar_editais(
    palavra_chave: str = Query(None, description="Palavra-chave para busca no PNCP"),
    orgao: str = Query(None, description="Nome do órgão público"),
    modalidade: str = Query(None, description="Modalidade da licitação"),
):
    resultados = buscar_editais(palavra_chave, orgao, modalidade)
    return {"quantidade": len(resultados), "resultados": resultados}

@router.post("/coletar")
def coletar_editais():
    resultados = buscar_editais()
    return {"status": "ok", "quantidade": len(resultados)}
