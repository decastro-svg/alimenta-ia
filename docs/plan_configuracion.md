# Plan de configuración

## Elementos de configuración (SCI)

| ID | Elemento | Ubicación | Responsable | Estado de línea base |
|---|---|---|---|---|
| SCI-01 | Código fuente | `src/` | Desarrollador | Snapshot corregido, versión declarada 1.0.1 en `pyproject.toml`; sin tag Git verificable |
| SCI-02 | Pruebas | `tests/` | QA | Snapshot corregido; suite ejecutada localmente |
| SCI-03 | Datos sintéticos | `data/` | Configuración y medición | CSV validado al cargar; datos ficticios |
| SCI-04 | Documentación | `docs/`, `README.md` | Product Owner | Actualizada para describir resultados y límites verificados |
| SCI-05 | Dependencias y configuración | `requirements.txt`, `pyproject.toml`, `.gitignore`, `.github/` | Configuración y medición | Python mínimo declarado como 3.12; workflow CI agregado. Repositorio privado `https://github.com/decastro-svg/alimenta-ia`; issue #1 creado. PR, revisión y release siguen pendientes |

## Convenciones propuestas

- Ramas: `main`, `feature/GH-XX-descripcion`, `fix/GH-XX-descripcion`.
- Commits: `tipo(GH-XX): mensaje` (`feat`, `fix`, `test`, `docs`, `chore`).
- PR: ticket asociado, pruebas ejecutadas y revisión de otro integrante; integrar solo con pytest aprobado.
- Una línea base remota requiere un commit y un tag anotado creados en el repositorio de GitHub. La rama `main` tiene el commit inicial `b064892`; las correcciones están en preparación en `feature/GH-04-calidad-y-reproducibilidad`. Aún no se ha creado un tag ni release.

## Cambios aplicados en esta copia

| Cambio | Elementos | Evidencia local |
|---|---|---|
| Validación de datos y CSV | `src/produccion.py`, `src/app.py`, `.gitignore` | Pruebas de tipos, campos vacíos, fechas, temperaturas, tasas CSV y etiquetas |
| Holdout reproducible | `src/detector_ia.py`, `src/app.py` | 28 registros de entrenamiento y 12 de evaluación; métricas verificadas |
| Ejecución y compatibilidad | `README.md`, `pyproject.toml`, `.github/workflows/tests.yml` | Python ≥3.12 declarado; workflow configurado, pendiente de ejecución remota |
| Reporte y límites | `docs/plan_medicion.md`, `docs/estado_validacion.md` | Valores locales distinguidos de afirmaciones que requieren GitHub |
