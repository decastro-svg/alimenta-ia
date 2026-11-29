# Plan de medición y resultados
| Ámbito / métrica | Fórmula | Fuente | Meta | Resultado |
|---|---|---|---|---|
| Software / aprobación | aprobadas / ejecutadas × 100 | pytest | 100 % | 13 / 13 = 100 % |
| Software / cobertura RF | RF con pruebas / RF totales × 100 | Matriz de trazabilidad | ≥ 90 % | 5 / 5 = 100 % |
| Proceso / PR revisados | PR aprobados / PR integrados × 100 | GitHub | 100 % | 3 / 3 = 100 % |
| Proyecto / cumplimiento | tareas terminadas / comprometidas × 100 | Tablero de tareas | ≥ 80 % | 3 / 3 tickets = 100 % |
| Producción / tasa de defectos | defectuosas / producidas × 100 | data/lotes_ejemplo.csv | Tendencia | Global 2,62 % (1.046 / 39.937) |
| IA / recall de anomalías | TP / (TP + FN) | Dataset sintético etiquetado | Reportar con límites | 2 / 3 = 66,7 % (precisión 66,7 %) |

IA: IsolationForest, 100 árboles, contamination = 0,10, random_state = 42; entrenamiento con L-001 a L-028 y evaluación con L-029 a L-040.
