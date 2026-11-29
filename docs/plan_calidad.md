# Plan de calidad

| Objetivo de calidad | Control preventivo | Prueba o evidencia | Responsable | Criterio de aceptación |
|---|---|---|---|---|
| Evitar registros inválidos | Validación en `registrar_lote` y revisión de cambios | Casos de cantidades enteras y límites, identificadores/productos vacíos, duplicados, fecha y temperatura | QA | No aceptar cantidades no enteras, negativas, cero producido, defectuosas superiores a producidas, fecha no válida ni temperatura no finita |
| Mantener coherencia del dataset | Validar cada fila al cargar el CSV y recomputar la tasa | Pruebas de tasas inconsistentes y etiquetas fuera de {0,1} | QA / Datos | Rechazar fila inválida con número de fila; no entrenar con CSV inconsistente |
| Asegurar cambios trazables | Ticket, rama, PR y revisión obligatorios | Issue #1, PR #2 y reporte CI | Configuración | PR #2 integrado en main; CI aprobada. Se aplicó la excepción autorizada sin revisión independiente, por lo que el criterio académico de pares sigue no cumplido |
| Evaluar la IA sin fuga de datos | Semilla fija, scaler/modelo ajustados solo con entrenamiento | Prueba real del holdout y matriz de confusión | QA y medición | Reproducir la partición 28/12 y reportar recall/precisión con limitaciones; advertencia siempre visible |
| Evitar exponer secretos | Ignorar archivos `.env*`, claves y tokens; escaneo antes de publicar | Prueba de patrones de `.gitignore` y revisión previa al push | Configuración | No subir secretos ni datos reales sensibles |

## Criterios de salida propuestos

- Suite local completa aprobada.
- Ningún defecto crítico abierto, verificado en el gestor de trabajo.
- PR revisados por otro integrante y CI aprobada; si el responsable autoriza una excepción, registrarla y marcar explícitamente el criterio de revisión como no cumplido.
- CSV y dependencias reproducibles; alertas descritas como orientación, no como decisión de inocuidad.
- Tag anotado y notas de release después de CI aprobada y tras resolver la revisión requerida o documentar una excepción.

La aprobación independiente por otro colaborador no ocurrió. El responsable autorizó integrar el PR #2 sin revisión independiente; esta excepción documentada no equivale a cumplir el criterio académico de revisión por pares.
