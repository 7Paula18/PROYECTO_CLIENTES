from fastapi import APIRouter
from modelos.facturas import Factura, FacturaCrear

router_facturas = APIRouter()

lista_facturas: list[Factura] = []

# =========================
# LISTAR FACTURAS
# =========================

@router_facturas.get("/facturas")
def listar_facturas():
    return {"facturas": lista_facturas}

# =========================
# CREAR FACTURA
# =========================

@router_facturas.post("/facturas", response_model=Factura)
def crear_factura(datos_factura: FacturaCrear):

    factura = Factura(
        id=len(lista_facturas) + 1,
        fecha=datos_factura.fecha,
        cliente=datos_factura.cliente,
        listatransacciones=datos_factura.listatransacciones,
        valortotal=datos_factura.valortotal
    )

    lista_facturas.append(factura)

    return factura

# =========================
# OBTENER FACTURA
# =========================

@router_facturas.get("/facturas/{factura_id}")
def obtener_factura(factura_id: int):

    for factura in lista_facturas:
        if factura.id == factura_id:
            return factura
    return {"mensaje": "Factura no encontrada"}

# =========================
# EDITAR FACTURA
# =========================

@router_facturas.put("/facturas/{factura_id}")
def editar_factura(
    factura_id: int,
    datos_factura: FacturaCrear
):

    for i, factura in enumerate(lista_facturas):

        if factura.id == factura_id:

            factura_editada = Factura(
                id=factura_id,
                fecha=datos_factura.fecha,
                cliente=datos_factura.cliente,
                listatransacciones=datos_factura.listatransacciones,
                valortotal=datos_factura.valortotal
            )

            lista_facturas[i] = factura_editada

            return factura_editada
    return {"mensaje": "Factura no encontrada"}

# =========================
# ELIMINAR FACTURA
# =========================

@router_facturas.delete("/facturas/{factura_id}")
def eliminar_factura(factura_id: int):

    for factura in lista_facturas:

        if factura.id == factura_id:

            lista_facturas.remove(factura)

            return {
                "mensaje": "Factura eliminada correctamente"
            }
    return {"mensaje": "Factura no encontrada"}