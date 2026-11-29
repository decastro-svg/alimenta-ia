import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from app import cargar
from detector_ia import ADVERTENCIA, entrenar, detectar, evaluar

RUTA = Path(__file__).resolve().parents[1] / "data" / "lotes_ejemplo.csv"


def test_dataset_tiene_al_menos_30_lotes_y_atipicos():
    lotes = cargar(RUTA)
    assert len(lotes) >= 30 and sum(l["etiqueta_atipico"] for l in lotes) >= 5


def test_detector_es_reproducible_con_semilla():
    lotes = cargar(RUTA)
    a = detectar(*entrenar(lotes), lotes)
    b = detectar(*entrenar(lotes), lotes)
    assert a == b


def test_evaluar_recall_y_advertencia():
    r = evaluar([1, 1, 0, 0], [1, 0, 0, 1])
    assert r["recall"] == 0.5 and r["precision"] == 0.5
    assert "orientativa" in ADVERTENCIA
