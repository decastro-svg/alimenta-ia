"""Punto de entrada: tablero de lotes y alertas (uso educativo)."""
import csv
from pathlib import Path
from calidad import tablero
from detector_ia import ADVERTENCIA, entrenar, detectar


def cargar(ruta):
    with open(ruta, newline="", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    for l in filas:
        l["producidas"] = int(l["producidas"]); l["defectuosas"] = int(l["defectuosas"])
        l["temperatura"] = float(l["temperatura"]); l["tasa_defectos"] = float(l["tasa_defectos"])
        l["etiqueta_atipico"] = int(l["etiqueta_atipico"])
    return filas


if __name__ == "__main__":
    lotes = cargar(Path(__file__).resolve().parents[1] / "data" / "lotes_ejemplo.csv")
    print(tablero(lotes))
    esc, modelo = entrenar(lotes)
    alertas = detectar(esc, modelo, lotes)
    print("Lotes con alerta:", [l["codigo"] for l, a in zip(lotes, alertas) if a])
    print(ADVERTENCIA)
