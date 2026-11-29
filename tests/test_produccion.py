import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pathlib import Path
import pytest
from produccion import tasa_defectos, validar_lote, registrar_lote, filtrar_por_producto


def test_tasa_caso_normal():
    assert tasa_defectos(200, 6) == 3.0


def test_cero_producidas_rechazado():
    with pytest.raises(ValueError):
        validar_lote(0, 0)


def test_negativos_rechazados():
    with pytest.raises(ValueError):
        validar_lote(100, -1)
    with pytest.raises(ValueError):
        validar_lote(-5, 0)


def test_defectuosas_mayores_que_producidas():
    with pytest.raises(ValueError):
        validar_lote(100, 101)


def test_registrar_lote_valido_y_duplicado():
    h = []
    registrar_lote(h, "L-001", "2026-03-01", "Jugo", 1000, 20, 72.0)
    assert len(h) == 1 and h[0]["tasa_defectos"] == 2.0
    with pytest.raises(ValueError):
        registrar_lote(h, "L-001", "2026-03-02", "Jugo", 900, 10, 71.5)


def test_filtrar_historial_por_producto():
    h = []
    registrar_lote(h, "L-001", "2026-03-01", "Jugo", 1000, 20, 72.0)
    registrar_lote(h, "L-002", "2026-03-02", "Yogur", 800, 8, 71.0)
    registrar_lote(h, "L-003", "2026-03-03", "Jugo", 900, 9, 72.5)
    assert [l["codigo"] for l in filtrar_por_producto(h, "jugo")] == ["L-001", "L-003"]


def test_gitignore_excluye_secretos():
    gi = (Path(__file__).resolve().parents[1] / ".gitignore").read_text()
    assert ".env" in gi
