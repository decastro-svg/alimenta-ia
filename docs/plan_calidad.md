# Plan de calidad

| Objetivo de calidad | Control preventivo | Prueba o evidencia | Responsable | Criterio de aceptación |
|---|---|---|---|---|
| Evitar registros inválidos | Validación en `registrar_lote` y revisión de cambios | Casos de cantidades enteras y límites, identificadores/productos vacíos, duplicados, fecha y temperatura | QA | No aceptar cantidades no enteras, negativas, cero producido, defectuosas superiores a producidas, fecha no válida ni temperatura no finita |
| Mantener coherencia del dataset | Validar cada fila al cargar el CSV y recomputar la tasa | Pruebas de tasas inconsistentes y etiquetas fuera de {0,1} | QA / Datos | Rechazar fila inválida con número de fila; no entrenar con CSV inconsistente |
| Asegurar cambios trazables | Ticket, rama, PR y revisión obligatorios | Issue #1, PR #2 y reporte CI | Configuración | PR #2 está abierto y CI aprobada; la revisión por otro integrante sigue pendiente |
| Evaluar la IA sin fuga de datos | Semilla fija, scaler/modelo ajustados solo con entrenamiento | Prueba real del holdout y matriz de confusión | QA y medición | Reproducir la partición 28/12 y reportar recall/precisión con limitaciones; advertencia siempre visible |
| Evitar exponer secretos | Ignorar archivos `.env*`, claves y tokens; escaneo antes de publicar | Prueba de patrones de `.gitignore` y revisión previa al push | Configuración | No subir secretos ni datos reales sensibles |

## Criterios de salida propuestos

- Suite local completa aprobada.
- Ningún defecto crítico abierto, verificado en el gestor de trabajo.
- PR revisados y CI aprobada en el repositorio remoto.
- CSV y dependencias reproducibles; alertas descritas como orientación, no como decisión de inocuidad.
- Tag anotado y notas de release después de revisión aprobada.

La aprobación por otro colaborador, la visibilidad para el docente y la publicación del tag requieren acciones pendientes en GitHub.
