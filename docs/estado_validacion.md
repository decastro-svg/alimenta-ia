# Estado de validación de esta copia

## Pruebas locales

El entorno de validación usa Python 3.14 y las dependencias exactas de `requirements.txt`. Comando ejecutado desde la raíz del proyecto:

```text
python -m pytest -q
31 passed
```

La suite comprueba, entre otros casos, cantidades no enteras y negativas, entradas vacías, fechas y temperaturas inválidas, coherencia del CSV, etiquetas binarias, reproducibilidad del holdout, reglas de evaluación y patrones de exclusión de secretos.

## Resultado reproducible del dataset

- Lotes: 40; etiquetas: 7 atípicos y 33 normales.
- Producidas: 39.937; defectuosas: 1.046; tasa global ponderada: 2,62 %.
- Holdout reproducible por orden de filas, no por orden cronológico: L-001–L-028 para entrenamiento; L-029–L-040 para evaluación. Las fechas del CSV se reinician en L-029, así que el conjunto no permite afirmar una evaluación temporal.
- Matriz de confusión: TP=2, FN=1, FP=1, TN=8.
- Recall: 66,7 %; precisión: 66,7 %.
- Lotes alertados en evaluación: L-030, L-032 y L-037.

La evaluación es pequeña: solo hay tres positivos en el bloque de prueba, por lo que una predicción cambia el recall en 33,3 puntos porcentuales. No representa validación industrial.

## Evidencia de GitHub y pendientes

- Repositorio privado: https://github.com/decastro-svg/alimenta-ia.
- Issue GH-04: https://github.com/decastro-svg/alimenta-ia/issues/1.
- PR #2: https://github.com/decastro-svg/alimenta-ia/pull/2; checks de CI aprobados.
- El responsable autorizó integrar sin aprobación independiente. Esta excepción queda registrada y **no satisface el criterio académico de revisión por pares**.
- El repositorio permanece privado; para que el docente lo vea, su propietario debe hacerlo público o invitarlo como colaborador.
- La creación del tag/release se realizará después del merge.

El archivo ZIP de entrada no incluía historial Git ni evidencias remotas. No se inventan aprobaciones ni capturas.

