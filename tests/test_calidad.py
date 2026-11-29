import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from calidad import resumen_lotes, tablero

LOTES = [{"producidas": 1000, "defectuosas": 20}, {"producidas": 500, "defectuosas": 10}]


def test_resumen_lotes():
    r = resumen_lotes(LOTES)
    assert r["lotes"] == 2 and r["tasa_global"] == 2.0


def test_resumen_vacio():
    assert resumen_lotes([])["lotes"] == 0


def test_tablero_muestra_tasa_y_conteo():
    t = tablero(LOTES)
    assert "Lotes registrados: 2" in t and "2.0 %" in t
