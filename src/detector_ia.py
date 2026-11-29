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
    tp = sum(1 for e, p in zip(etiquetas, predicciones) if e == 1 and p == 1)
    fn = sum(1 for e, p in zip(etiquetas, predicciones) if e == 1 and p == 0)
    fp = sum(1 for e, p in zip(etiquetas, predicciones) if e == 0 and p == 1)
    tn = sum(1 for e, p in zip(etiquetas, predicciones) if e == 0 and p == 0)
    recall = tp / (tp + fn) if (tp + fn) else None
    precision = tp / (tp + fp) if (tp + fp) else None
    return {"TP": tp, "FN": fn, "FP": fp, "TN": tn,
            "recall": recall, "precision": precision}
