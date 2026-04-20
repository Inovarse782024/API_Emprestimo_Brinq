from fastapi import APIRouter, HTTPException
from schemas.produto import brinquedoCreate, brinquedoOut
from services.lanchonete_service import service

router = APIRouter(prefix="/brinquedo", tags=["brinquedos"])


@router.post("", response_model=brinquedoOut)
def criar(payload: brinquedoCreate):
    produto = service.criar_brinquedo(
        payload.id,
        payload.nome,
        payload.categoria,
        payload.faixa_etaria_minima,
        payload.disponivel
    )
    return brinquedoOut(**brinquedo.__dict__)


@router.get("/{id}", response_model=brinquedoOut)
def obter(id: int):
    brinquedo = service.obter_brinquedo(brinquedo)
    if not brinquedo:
        raise HTTPException(status_code=404, detail="Brinquedo não encontrado")
    return brinquedoOut(**brinquedo.__dict__)
