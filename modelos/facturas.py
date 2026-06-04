from pydantic import BaseModel

class FacturaCrear(BaseModel):
    fecha: str
    cliente: str
    listatransacciones: list
    valortotal: float

class Factura(BaseModel):
    id: int
    fecha: str
    cliente: str
    listatransacciones: list
    valortotal: float