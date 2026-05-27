from fastapi import FastAPI, HTTPException, Security, status
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, Field
import math
import crud
from database import db_aeroporti

app = FastAPI(title="API Gestione Aeroporti")

CHIAVE = "chiave"
header_chiave = APIKeyHeader(name="X-API-KEY", auto_error=False)

class NuovoAeroporto(BaseModel):
    codice: str = Field(..., min_length=3, max_length=3, description="Codice IATA di 3 lettere")
    città: str

def controlla_chiave(chiave_ricevuta: str = Security(header_chiave)):
    if chiave_ricevuta != CHIAVE:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Chiave segreta non valida"
        )
    return chiave_ricevuta

@app.get("/aeroporti")
def ottieni_tutti(page: int = 1, size: int = 2):
    dati = crud.get_aeroporti(page, size)
    totale_aeroporti = len(db_aeroporti)
    pagine_totali = math.ceil(totale_aeroporti / size) if size > 0 else 1

    return {
        "page": page,
        "size": size,
        "total": pagine_totali,
        "data": dati
    }

@app.get("/aeroporti/{id_cercato}")
def ottieni_singolo(id_cercato: int):
    for a in db_aeroporti:
        if a["id"] == id_cercato:
            return a
    raise HTTPException(status_code=404, detail="Aeroporto non trovato")

@app.post("/aeroporti", status_code=status.HTTP_201_CREATED)
def crea_aeroporto(aeroporto: NuovoAeroporto, chiave: str = Security(controlla_chiave)):
    for a in db_aeroporti:
        if a["codice"].upper() == aeroporto.codice.upper():
            raise HTTPException(status_code=400, detail="Codice aeroporto già esistente")
    
    nuovo_id = max([a["id"] for a in db_aeroporti], default=0) + 1
    
    nuovo_elemento = {
        "id": nuovo_id,
        "codice": aeroporto.codice.upper(),
        "città": aeroporto.città
    }
    db_aeroporti.append(nuovo_elemento)
    return nuovo_elemento

@app.delete("/aeroporti/{id_da_cancellare}")
def elimina_aeroporto(id_da_cancellare: int, chiave: str = Security(controlla_chiave)):
    for a in db_aeroporti:
        if a["id"] == id_da_cancellare:
            db_aeroporti.remove(a)
            return {"message": f"Aeroporto con ID {id_da_cancellare} eliminato"}
    raise HTTPException(status_code=404, detail="Aeroporto non trovato")