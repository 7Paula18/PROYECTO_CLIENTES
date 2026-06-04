from pydantic import BaseModel

class TransaccionCrear(BaseModel):
    descripcion: str
    factura: list

class Transaccion(BaseModel):
    id: int
    valorunitario: int
    cantidad: int
    facturaid: int