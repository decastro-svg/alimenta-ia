import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pytest
from produccion import registrar_lote, tasa_defectos


@pytest.mark.parametrize("producidas,defectuosas", [(2.5, 1), (10, 1.5), (True, 0), (10, False)])
def test_tasa_rechaza_cantidades_que_no_son_enteros(producidas, defectuosas):
    with pytest.raises(ValueError, match="enteros"):
        tasa_defectos(producidas, defectuosas)


@pytest.mark.parametrize("codigo,producto", [("   ", "Jugo"), ("L-1", "  ")])
def test_registro_rechaza_codigo_o_producto_en_blanco(codigo, producto):
    with pytest.raises(ValueError, match="obligatorios"):
        registrar_lote([], codigo, "2026-03-01", producto, 10, 1, 20.0)


@pytest.mark.parametrize("temperatura", ["caliente", float("nan"), float("inf"), True])
def test_registro_rechaza_temperatura_no_finita_o_no_numerica(temperatura):
    with pytest.raises(ValueError, match="temperatura"):
        registrar_lote([], "L-1", "2026-03-01", "Jugo", 10, 1, temperatura)


def test_registro_exige_fecha_iso_de_calendario():
    with pytest.raises(ValueError, match="Fecha"):
        registrar_lote([], "L-1", "2026-02-30", "Jugo", 10, 1, 20.0)


def test_registro_normaliza_codigo_y_producto_para_evitar_duplicados():
    historial = []
    registrar_lote(historial, " L-1 ", "2026-03-01", " Jugo ", 10, 1, 20.0)
    with pytest.raises(ValueError, match="duplicado"):
        registrar_lote(historial, "L-1", "2026-03-02", "Jugo", 10, 0, 20.0)
    assert historial[0]["codigo"] == "L-1"
    assert historial[0]["producto"] == "Jugo"


def test_evaluar_holdout_reproduce_metricas_del_csv():
    import detector_ia

    evaluar_holdout = getattr(detector_ia, "evaluar_holdout", None)
    assert callable(evaluar_holdout), "falta una evaluación holdout reproducible"

    from app import cargar

    raiz = Path(__file__).resolve().parents[1]
    lotes = cargar(raiz / "data" / "lotes_ejemplo.csv")
    resultado = evaluar_holdout(lotes)
    assert resultado["entrenamiento"]["cantidad"] == 28
    assert resultado["evaluacion"]["cantidad"] == 12
    assert resultado["entrenamiento"]["ultimo_codigo"] == "L-028"
    assert resultado["evaluacion"]["primer_codigo"] == "L-029"
    assert resultado["metricas"] == {
        "TP": 2, "FN": 1, "FP": 1, "TN": 8,
        "recall": pytest.approx(2 / 3), "precision": pytest.approx(2 / 3),
    }
    alertados = [p["codigo"] for p in resultado["predicciones"] if p["alerta"]]
    assert alertados == ["L-030", "L-032", "L-037"]


def test_evaluar_rechaza_etiquetas_y_predicciones_desalineadas():
    import detector_ia

    with pytest.raises(ValueError, match="misma longitud"):
        detector_ia.evaluar([1, 0], [1])


def test_evaluar_rechaza_valores_no_binarios():
    import detector_ia

    with pytest.raises(ValueError, match="0 o 1"):
        detector_ia.evaluar([1, 2], [1, 0])


def _escribir_csv(tmp_path, tasa="10.00", etiqueta="0"):
    contenido = (
        "codigo,fecha,producto,producidas,defectuosas,temperatura,tasa_defectos,etiqueta_atipico\n"
        f"L-001,2026-03-01,Jugo,10,2,20.0,{tasa},{etiqueta}\n"
    )
    ruta = tmp_path / "lotes.csv"
    ruta.write_text(contenido, encoding="utf-8")
    return ruta


def test_cargar_rechaza_tasa_csv_inconsistente(tmp_path):
    from app import cargar

    with pytest.raises(ValueError, match="tasa_defectos"):
        cargar(_escribir_csv(tmp_path, tasa="10.00"))


def test_cargar_rechaza_etiqueta_no_binaria(tmp_path):
    from app import cargar

    with pytest.raises(ValueError, match="etiqueta_atipico"):
        cargar(_escribir_csv(tmp_path, tasa="20.00", etiqueta="2"))


def test_gitignore_protege_variantes_de_archivos_env():
    raiz = Path(__file__).resolve().parents[1]
    reglas = (raiz / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert ".env.*" in reglas
    assert "!.env.example" in reglas
