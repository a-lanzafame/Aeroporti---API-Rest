from database import db_aeroporti

def get_aeroporti (page: int, size:int):
    start = (page - 1 ) * size
    end = start + size
    return db_aeroporti[start:end]

def get_aeroporto(aeroporto_id: int):
    for aero in db_aeroporti:
        if aero["id"] == aeroporto_id:
            return aero
    return None

def create_aeroporto(aeroporto_data: dict):
    new_id = max([a["id"] for a in db_aeroporti], default=0) + 1
    new_aero = {
        "id": new_id,
        "codice": aeroporto_data["codice"].upper(),
        "città": aeroporto_data["città"]
    }
    db_aeroporti.append(new_aero)
    return new_aero

def delete_aeroporto(aeroporto_id: int):
    for aero in db_aeroporti:
        if aero["id"] == aeroporto_id:
            db_aeroporti.remove(aero)
            return True
    return False