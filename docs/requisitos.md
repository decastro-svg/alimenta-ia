# Requisitos, riesgos y trazabilidad (ALIMENTA-IA)

## Requisitos
| ID | Requisito / criterio de aceptación | Prioridad | Ticket | Archivo (SCI) | Prueba o evidencia |
|---|---|---|---|---|---|
| RF-01 | Registrar lote con código no vacío y único, fecha `AAAA-MM-DD`, producto no vacío, unidades enteras válidas y temperatura numérica finita. | Alta | GH-01 | `src/produccion.py` | `test_registrar_lote_valido_y_duplicado`; `test_tasa_rechaza_cantidades_que_no_son_enteros`; `test_registro_exige_fecha_iso_de_calendario`; `test_registro_rechaza_temperatura_no_finita_o_no_numerica` |
| RF-02 | Calcular % de defectos = (defectuosas / producidas) × 100. | Alta | GH-01 / GH-02 | src/produccion.py, src/calidad.py | test_tasa_caso_normal; test_resumen_lotes |
| RF-03 | Consultar historial y filtrar por producto. | Media | GH-02 | src/produccion.py | test_filtrar_historial_por_producto |
| RF-04 | Tablero con tasa de defectos y conteo de lotes. | Media | GH-02 | src/calidad.py | test_tablero_muestra_tasa_y_conteo |
| RF-05 | Marcar lotes atípicos con IA, evaluar sobre holdout y mostrar advertencia de uso orientativo. | Alta | GH-03 | `src/detector_ia.py`, `src/app.py` | `test_evaluar_holdout_reproduce_metricas_del_csv`; `test_evaluar_recall_y_advertencia` |
| RNF-01 | No aceptar unidades negativas ni defectuosas > producidas. | Alta | GH-01 | src/produccion.py | test_cero_producidas_rechazado; test_negativos_rechazados; test_defectuosas_mayores_que_producidas |
| RNF-02 | Cada cambio integrado con ticket, PR y pruebas. | Alta | Todos | GitHub | Auditoría del historial de PR |
| RNF-03 | Resultados reproducibles; Python ≥3.12, dependencias y datos versionados. | Media | GH-03 | `pyproject.toml`, `requirements.txt`, `data/` | `test_evaluar_holdout_reproduce_metricas_del_csv` |
| RNF-04 | Sin secretos ni datos reales sensibles en el repositorio. | Alta | GH-01 | `.gitignore` | `test_gitignore_excluye_secretos`; `test_gitignore_protege_variantes_de_archivos_env`; revisión antes de publicar |

## Riesgos priorizados (P × I)
| Riesgo | P | I | Nivel | Mitigación |
|---|---|---|---|---|
| R1. Aceptar lotes con datos inválidos | 4 | 5 | 20 | Validación en `validar_lote`, pruebas de casos límite, criterio de salida de cero defectos críticos |
| R2. Interpretar una alerta de IA como decisión de inocuidad / falsos positivos o negativos | 3 | 5 | 15 | Advertencia orientativa, recall y precisión con límites, revisión de un profesional |
| R3. Cambios sin trazabilidad o pérdida de versiones | 3 | 4 | 12 | Ticket + rama + PR + pruebas, main protegida, líneas base y tag anotado |
