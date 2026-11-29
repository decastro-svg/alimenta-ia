"""Detección de lotes atípicos con IsolationForest (RF-05, RNF-03).

Las alertas son apoyo analítico: no sustituyen controles de inocuidad,
evaluación de laboratorio ni decisiones de profesionales responsables.
"""
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

SEMILLA = 42
ADVERTENCIA = ("Alerta orientativa generada por un modelo estadístico sobre datos "
               "sintéticos; requiere revisión de un profesional responsable.")
VARIABLES = ["producidas", "temperatura", "tasa_defectos"]


def _matriz(lotes):
    return np.array([[l[v] for v in VARIABLES] for l in lotes], dtype=float)


def entrenar(lotes_entrenamiento, contaminacion=0.1):
    if len(lotes_entrenamiento) < 2:
        raise ValueError("Se requieren al menos dos lotes para entrenar")
    if (isinstance(contaminacion, bool)
            or not isinstance(contaminacion, (int, float))
            or not np.isfinite(contaminacion)
            or not 0 < contaminacion <= 0.5):
        raise ValueError("La contaminación debe estar entre 0 y 0.5")
    esc = StandardScaler().fit(_matriz(lotes_entrenamiento))
    modelo = IsolationForest(n_estimators=100, contamination=contaminacion,
                             random_state=SEMILLA)
    modelo.fit(esc.transform(_matriz(lotes_entrenamiento)))
    return esc, modelo


def detectar(esc, modelo, lotes):
    """Devuelve una lista de 1 (atípico) o 0 (normal) por lote."""
    pred = modelo.predict(esc.transform(_matriz(lotes)))
    return [1 if p == -1 else 0 for p in pred]


def evaluar(etiquetas, predicciones):
    """Matriz de confusión básica, recall y precisión (si hay denominador)."""
    if len(etiquetas) != len(predicciones):
        raise ValueError("Etiquetas y predicciones deben tener la misma longitud")
    valores = [*etiquetas, *predicciones]
    if any(isinstance(v, bool) or not isinstance(v, (int, np.integer)) or v not in (0, 1)
           for v in valores):
        raise ValueError("Etiquetas y predicciones deben ser 0 o 1")
    tp = sum(1 for e, p in zip(etiquetas, predicciones) if e == 1 and p == 1)
    fn = sum(1 for e, p in zip(etiquetas, predicciones) if e == 1 and p == 0)
    fp = sum(1 for e, p in zip(etiquetas, predicciones) if e == 0 and p == 1)
    tn = sum(1 for e, p in zip(etiquetas, predicciones) if e == 0 and p == 0)
    recall = tp / (tp + fn) if (tp + fn) else None
    precision = tp / (tp + fp) if (tp + fp) else None
    return {"TP": tp, "FN": fn, "FP": fp, "TN": tn,
            "recall": recall, "precision": precision}


def evaluar_holdout(lotes, proporcion_entrenamiento=0.7, contaminacion=0.1):
    """Entrena en el primer bloque y mide una sola vez en el bloque posterior.

    Las etiquetas solo se consultan después de predecir, para calcular métricas.
    El orden del conjunto se conserva para reproducir el ejercicio del taller.
    """
    if len(lotes) < 3:
        raise ValueError("Se requieren al menos tres lotes para separar entrenamiento y evaluación")
    if (isinstance(proporcion_entrenamiento, bool)
            or not isinstance(proporcion_entrenamiento, (int, float))
            or not np.isfinite(proporcion_entrenamiento)
            or not 0 < proporcion_entrenamiento < 1):
        raise ValueError("La proporción de entrenamiento debe estar entre 0 y 1")
    corte = int(len(lotes) * proporcion_entrenamiento)
    if corte < 2 or corte >= len(lotes):
        raise ValueError("La partición debe dejar al menos dos lotes de entrenamiento y uno de evaluación")

    entrenamiento = lotes[:corte]
    evaluacion = lotes[corte:]
    escalador, modelo = entrenar(entrenamiento, contaminacion=contaminacion)
    predicciones = detectar(escalador, modelo, evaluacion)
    etiquetas = [lote["etiqueta_atipico"] for lote in evaluacion]
    metricas = evaluar(etiquetas, predicciones)
    return {
        "entrenamiento": {
            "cantidad": len(entrenamiento),
            "primer_codigo": entrenamiento[0]["codigo"],
            "ultimo_codigo": entrenamiento[-1]["codigo"],
        },
        "evaluacion": {
            "cantidad": len(evaluacion),
            "primer_codigo": evaluacion[0]["codigo"],
            "ultimo_codigo": evaluacion[-1]["codigo"],
        },
        "metricas": metricas,
        "predicciones": [
            {"codigo": lote["codigo"], "etiqueta_real": etiqueta, "alerta": prediccion == 1}
            for lote, etiqueta, prediccion in zip(evaluacion, etiquetas, predicciones)
        ],
    }
