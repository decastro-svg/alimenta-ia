"""Registro y consulta de lotes de producción (RF-01, RF-03, RNF-01)."""
from datetime import date
import math


def tasa_defectos(producidas: int, defectuosas: int) -> float:
    """Porcentaje de unidades defectuosas; las cantidades deben ser enteros."""
    cantidades = (producidas, defectuosas)
    if any(isinstance(valor, bool) or not isinstance(valor, int) for valor in cantidades):
        raise ValueError("Las cantidades deben ser enteros")
    if producidas <= 0 or defectuosas < 0 or defectuosas > producidas:
        raise ValueError("Cantidades inválidas")
    return 100 * defectuosas / producidas


def validar_lote(producidas: int, defectuosas: int) -> float:
    """Rechaza cantidades inválidas (RNF-01) y devuelve la tasa de defectos."""
    return tasa_defectos(producidas, defectuosas)


def registrar_lote(historial: list, codigo: str, fecha: str, producto: str,
                   producidas: int, defectuosas: int, temperatura: float) -> dict:
    """Agrega un lote al historial si cumple las reglas de validación (RF-01)."""
    if not isinstance(codigo, str) or not isinstance(producto, str):
        raise ValueError("Código y producto son obligatorios")
    codigo = codigo.strip()
    producto = producto.strip()
    if not codigo or not producto:
        raise ValueError("Código y producto son obligatorios")
    if any(l["codigo"] == codigo for l in historial):
        raise ValueError("Código de lote duplicado")
    if not isinstance(fecha, str):
        raise ValueError("Fecha inválida; use AAAA-MM-DD")
    try:
        fecha_validada = date.fromisoformat(fecha)
    except ValueError as exc:
        raise ValueError("Fecha inválida; use AAAA-MM-DD") from exc
    if fecha_validada.isoformat() != fecha:
        raise ValueError("Fecha inválida; use AAAA-MM-DD")
    if (isinstance(temperatura, bool)
            or not isinstance(temperatura, (int, float))
            or not math.isfinite(temperatura)):
        raise ValueError("La temperatura debe ser un número finito")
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
