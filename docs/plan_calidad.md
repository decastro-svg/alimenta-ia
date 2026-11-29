# Plan de calidad
| Objetivo de calidad | Control preventivo | Prueba o evidencia | Responsable | Criterio de aceptación |
|---|---|---|---|---|
| Evitar registros inválidos | Validación en `validar_lote` y revisión de PR con la definición de terminado | Pruebas pytest de casos límite (cero, negativos, defectuosas > producidas, duplicado) | QA | 100 % de pruebas de validación aprobadas; ningún lote inválido aceptado |
| Asegurar cambios trazables | Convención de ramas y commits; main protegida; ticket obligatorio | Historial de Git y PR vinculados a tickets | Configuración | 100 % de los cambios con ticket, PR revisado y pruebas |
| Detectar fallas de IA | Semilla fija, datos de evaluación separados y advertencia orientativa | Recall y precisión sobre dataset etiquetado; revisión manual de alertas | QA y Medición | Valor reportado con limitaciones; la alerta siempre muestra la advertencia |

Criterios de salida (liberación): cero defectos críticos abiertos, pruebas obligatorias aprobadas y PR revisados.
