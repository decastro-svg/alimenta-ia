"""Registro y consulta de lotes de producción (RF-01, RF-03, RNF-01)."""
from datetime import date


def tasa_defectos(producidas: int, defectuosas: int) -> float:
    """Porcentaje de unidades defectuosas de un lote (RF-02)."""
    if producidas <= 0 or defectuosas < 0 or defectuosas > producidas:
        raise ValueError("Cantidades inválidas")
    return 100 * defectuosas / producidas


def validar_lote(producidas: int, defectuosas: int) -> float:
    """Rechaza cantidades inválidas (RNF-01) y devuelve la tasa de defectos."""
    return tasa_defectos(producidas, defectuosas)


def registrar_lote(historial: list, codigo: str, fecha: str, producto: str,
                   producidas: int, defectuosas: int, temperatura: float) -> dict:
    """Agrega un lote al historial si cumple las reglas de validación (RF-01)."""
    if not codigo or not producto:
        raise ValueError("Código y producto son obligatorios")
    if any(l["codigo"] == codigo for l in historial):
        raise ValueError("Código de lote duplicado")
    date.fromisoformat(fecha)  # lanza ValueError si el formato es inválido
    lote = {
        "codigo": codigo, "fecha": fecha, "producto": producto,
        "producidas": producidas, "defectuosas": defectuosas,
        "temperatura": temperatura,
        "tasa_defectos": validar_lote(producidas, defectuosas),
    }
    historial.append(lote)
    return lote


def filtrar_por_producto(historial: list, producto: str) -> list:
    """Consulta del historial filtrado por producto (RF-03)."""
    return [l for l in historial if l["producto"].lower() == producto.lower()]
