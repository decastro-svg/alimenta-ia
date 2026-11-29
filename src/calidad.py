"""Indicadores de calidad de producción (RF-02, RF-04)."""


def resumen_lotes(historial: list) -> dict:
    """Resumen general: conteo de lotes y tasa de defectos agregada."""
    if not historial:
        return {"lotes": 0, "producidas": 0, "defectuosas": 0, "tasa_global": 0.0}
    prod = sum(l["producidas"] for l in historial)
    defe = sum(l["defectuosas"] for l in historial)
    return {"lotes": len(historial), "producidas": prod, "defectuosas": defe,
            "tasa_global": round(100 * defe / prod, 2)}


def tablero(historial: list) -> str:
    """Texto de tablero con tasa de defectos y conteo de lotes (RF-04)."""
    r = resumen_lotes(historial)
    return (f"Lotes registrados: {r['lotes']}\n"
            f"Unidades producidas: {r['producidas']}\n"
            f"Unidades defectuosas: {r['defectuosas']}\n"
            f"Tasa de defectos global: {r['tasa_global']} %")
