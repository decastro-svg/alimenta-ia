# ALIMENTA-IA

Prototipo académico para NutriAlimentos S.A.S. (empresa simulada): registro y validación de lotes, indicadores agregados y detección orientativa de anomalías con IsolationForest. **Todos los datos son sintéticos.** Las alertas no sustituyen controles de inocuidad, análisis de laboratorio ni decisiones de profesionales responsables.

## Requisitos

- Python **3.12 o superior** (por las versiones fijadas de NumPy y scikit-learn).
- Git es necesario para publicar cambios; no es necesario para ejecutar el prototipo.

## Instalación y ejecución

Desde la carpeta `alimenta-ia`:

```bash
python -m venv .venv
```

Activar el entorno:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (Git Bash)
source .venv/Scripts/activate

# Linux / macOS
source .venv/bin/activate
```

Instalar dependencias y ejecutar las pruebas y la aplicación:

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python src/app.py
```

La aplicación muestra los indicadores del CSV y evalúa el detector con una partición holdout reproducible por orden de filas (no es un corte cronológico): 70 % inicial para entrenamiento y 30 % final para evaluación. Las etiquetas se usan solo después de predecir, para calcular métricas.

## Estructura

- `src/`: registro, indicadores, carga validada y detector de anomalías.
- `tests/`: pruebas unitarias y de regresión.
- `data/`: CSV ficticio; no contiene datos operativos.
- `docs/`: requisitos, planes y resultados de validación.
- `.github/workflows/tests.yml`: ejecución automática de pruebas en push y pull request.

## Interpretación y limitaciones

La evaluación contiene solo 12 lotes y 3 anomalías; una clasificación cambia el recall en 33,3 puntos porcentuales. No generalizar estas métricas a producción. `contamination=0.10` es un parámetro del modelo, no una tasa real de riesgo alimentario. El tablero es de texto; no hay interfaz gráfica ni conexión con equipos o sistemas industriales.

Los valores en `tasa_defectos` del CSV están redondeados a dos decimales. El programa valida el archivo contra los conteos de origen antes de usarlo.
