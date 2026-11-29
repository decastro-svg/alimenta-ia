"""Punto de entrada: tablero de lotes y alertas (uso educativo)."""
import csv
import math
from pathlib import Path
from calidad import tablero
from detector_ia import ADVERTENCIA, evaluar_holdout
from produccion import registrar_lote


def cargar(ruta):
    """Carga y valida el CSV, sus tasas derivadas y sus etiquetas binarias."""
    with open(ruta, newline="", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    lotes = []
    for numero_fila, fila in enumerate(filas, start=2):
        try:
            lote = registrar_lote(
                lotes,
                fila["codigo"], fila["fecha"], fila["producto"],
                int(fila["producidas"]), int(fila["defectuosas"]),
                float(fila["temperatura"]),
            )
            tasa_archivo = float(fila["tasa_defectos"])
            if (not math.isfinite(tasa_archivo)
                    or round(tasa_archivo, 2) != round(lote["tasa_defectos"], 2)):
                raise ValueError("tasa_defectos no coincide con las cantidades")
            etiqueta = int(fila["etiqueta_atipico"])
            if etiqueta not in (0, 1):
                raise ValueError("etiqueta_atipico debe ser 0 o 1")
            lote["etiqueta_atipico"] = etiqueta
        except (KeyError, TypeError, ValueError, OverflowError) as exc:
            raise ValueError(f"Fila {numero_fila}: {exc}") from exc
    return lotes


if __name__ == "__main__":
    lotes = cargar(Path(__file__).resolve().parents[1] / "data" / "lotes_ejemplo.csv")
    print(tablero(lotes))
    resultado = evaluar_holdout(lotes, proporcion_entrenamiento=0.7, contaminacion=0.10)
    entrenamiento = resultado["entrenamiento"]
    evaluacion = resultado["evaluacion"]
    metricas = resultado["metricas"]
    alertas = [p["codigo"] for p in resultado["predicciones"] if p["alerta"]]
    print()
    print("Evaluación holdout (sin entrenar con los lotes evaluados):")
    print(f"Entrenamiento: {entrenamiento['cantidad']} lotes, "
          f"{entrenamiento['primer_codigo']} a {entrenamiento['ultimo_codigo']}")
    print(f"Evaluación: {evaluacion['cantidad']} lotes, "
          f"{evaluacion['primer_codigo']} a {evaluacion['ultimo_codigo']}")
    print("Matriz de confusión:",
          f"TP={metricas['TP']}, FN={metricas['FN']}, "
          f"FP={metricas['FP']}, TN={metricas['TN']}")
    print(f"Recall: {metricas['recall']:.1%}; precisión: {metricas['precision']:.1%}")
    print("Alertas en evaluación:", alertas)
    print(ADVERTENCIA)
