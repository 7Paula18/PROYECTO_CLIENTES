from fastapi import APIRouter
from modelos.transacciones import Transaccion, TransaccionCrear

router_transacciones = APIRouter()

lista_transacciones: list[Transaccion] = []

# =========================
# LISTAR
# =========================

@router_transacciones.get("/transacciones")
def listar_transacciones():
    return {"transacciones": lista_transacciones}

# =========================
# CREAR
# =========================

@router_transacciones.post("/transacciones", response_model=Transaccion)
def crear_transaccion(transaccion: TransaccionCrear):

    transaccion = Transaccion(
        id=len(lista_transacciones) + 1,
        descripcion=transaccion.descripcion,
        factura=transaccion.factura
    )

    lista_transacciones.append(transaccion)

    return transaccion

# =========================
# OBTENER
# =========================

@router_transacciones.get("/transacciones/{transaccion_id}")
def obtener_transaccion(transaccion_id: int):

    for transaccion in lista_transacciones:

        if transaccion.id == transaccion_id:
            return transaccion
    return {"mensaje": "Transaccion no encontrada"}

# =========================
# EDITAR
# =========================

@router_transacciones.put("/transacciones/{transaccion_id}")
def editar_transaccion(transaccion_id: int, datos: TransaccionCrear):

    for i, transaccion in enumerate(lista_transacciones):

        if transaccion.id == transaccion_id:

            nueva = Transaccion(
                id=transaccion_id,
                descripcion=datos.descripcion,
                factura=datos.factura
            )

            lista_transacciones[i] = nueva

            return nueva
    return {"mensaje": "Transaccion no encontrada"}

# =========================
# ELIMINAR
# =========================

@router_transacciones.delete("/transacciones/{transaccion_id}")
def eliminar_transaccion(transaccion_id: int):

    for transaccion in lista_transacciones:

        if transaccion.id == transaccion_id:

            lista_transacciones.remove(transaccion)

            return {"mensaje": "Transacción eliminada correctamente"}
    return {"mensaje": "Transacción no encontrada"}