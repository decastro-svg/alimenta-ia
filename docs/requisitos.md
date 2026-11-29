# Requisitos, riesgos y trazabilidad (ALIMENTA-IA)

## Requisitos
| ID | Requisito / criterio de aceptación | Prioridad | Ticket | Archivo (SCI) | Prueba o evidencia |
|---|---|---|---|---|---|
| RF-01 | Registrar lote con identificador único, fecha, producto y cantidades válidas. | Alta | GH-01 | src/produccion.py | test_registrar_lote_valido_y_duplicado |
| RF-02 | Calcular % de defectos = (defectuosas / producidas) × 100. | Alta | GH-01 / GH-02 | src/produccion.py, src/calidad.py | test_tasa_caso_normal; test_resumen_lotes |
| RF-03 | Consultar historial y filtrar por producto. | Media | GH-02 | src/produccion.py | test_filtrar_historial_por_producto |
| RF-04 | Tablero con tasa de defectos y conteo de lotes. | Media | GH-02 | src/calidad.py | test_tablero_muestra_tasa_y_conteo |
| RF-05 | Marcar lotes atípicos con IA y mostrar advertencia orientativa. | Alta | GH-03 | src/detector_ia.py | test_detector_es_reproducible_con_semilla; test_evaluar_recall_y_advertencia |
| RNF-01 | No aceptar unidades negativas ni defectuosas > producidas. | Alta | GH-01 | src/produccion.py | test_cero_producidas_rechazado; test_negativos_rechazados; test_defectuosas_mayores_que_producidas |
| RNF-02 | Cada cambio integrado con ticket, PR y pruebas. | Alta | Todos | GitHub | Auditoría del historial de PR |
| RNF-03 | Resultados reproducibles (dependencias y datos versionados). | Media | GH-03 | requirements.txt, data/ | test_detector_es_reproducible_con_semilla |
| RNF-04 | Sin secretos ni datos reales sensibles en el repositorio. | Alta | GH-01 | .gitignore | test_gitignore_excluye_secretos; revisión de archivos |

## Riesgos priorizados (P × I)
| Riesgo | P | I | Nivel | Mitigación |
|---|---|---|---|---|
| R1. Aceptar lotes con datos inválidos | 4 | 5 | 20 | Validación en `validar_lote`, pruebas de casos límite, criterio de salida de cero defectos críticos |
| R2. Interpretar una alerta de IA como decisión de inocuidad / falsos positivos o negativos | 3 | 5 | 15 | Advertencia orientativa, recall y precisión con límites, revisión de un profesional |
| R3. Cambios sin trazabilidad o pérdida de versiones | 3 | 4 | 12 | Ticket + rama + PR + pruebas, main protegida, líneas base y tag anotado |
