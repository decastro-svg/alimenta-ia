# Plan de medición y resultados

| Ámbito / métrica | Fórmula / método | Fuente | Resultado verificado | Interpretación |
|---|---|---|---|---|
| Pruebas automatizadas | aprobadas / ejecutadas × 100 | pytest local | 31 / 31 = 100 % | Suite ejecutada en el entorno local descrito en `estado_validacion.md`; no implica que GitHub Actions haya corrido. |
| Cobertura de requisitos | RF con al menos una prueba / RF totales × 100 | Matriz de trazabilidad | 5 / 5 = 100 % | Es trazabilidad de requisitos, no cobertura de líneas o ramas de código. |
| PR revisados | PR con revisión aprobada / PR integrados × 100 | GitHub | Pendiente | Repo privado `https://github.com/decastro-svg/alimenta-ia`, issue #1 abierto; el PR y su revisión aún no existen. No afirmar 3/3 hasta tener evidencia. |
| Cumplimiento del proyecto | tareas cerradas / tareas comprometidas × 100 | Tablero de tareas | No verificable | No se incluyó tablero ni historial de tickets. |
| Producción / tasa global | defectuosas / producidas × 100 | `data/lotes_ejemplo.csv` | 1.046 / 39.937 = 2,62 % | Tasa agregada ponderada por unidades, no promedio simple de porcentajes por lote. |
| IA / recall | TP / (TP + FN) | Holdout etiquetado | 2 / 3 = 66,7 % | 12 lotes de evaluación; una clasificación cambia el recall en 33,3 puntos. |
| IA / precisión | TP / (TP + FP) | Holdout etiquetado | 2 / 3 = 66,7 % | 1 falso positivo y 1 falso negativo en el conjunto pequeño. |

## Protocolo reproducible de IA

IsolationForest: 100 árboles, `contamination=0.10`, `random_state=42`. Se ajusta `StandardScaler` e IsolationForest únicamente con L-001 a L-028 (28 lotes); se evalúa una vez con L-029 a L-040 (12 lotes). Las etiquetas de evaluación se consultan después de predecir. La implementación y la prueba correspondiente están en `src/detector_ia.py` y `tests/test_hardening.py`.

La tasa de defectos de lotes atípicos es **6,09 % agregada ponderada** (426 / 6.998 unidades); el promedio aritmético de los porcentajes por lote es **6,12 %**. Para los lotes normales ambos métodos redondean a 1,88 %. Se deben llamar por su nombre para no confundirlos.

Las métricas de IA son didácticas, inestables por el tamaño de muestra y no se deben usar para decisiones de inocuidad ni generalizar a una planta real.
