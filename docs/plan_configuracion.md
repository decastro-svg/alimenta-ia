# Plan de configuración
## Elementos de configuración (SCI)
| ID | Elemento | Ubicación | Responsable | Línea base |
|---|---|---|---|---|
| SCI-01 | Código fuente | src/ | Desarrollador | BL-1 (v1.0.0) |
| SCI-02 | Pruebas | tests/ | QA | BL-1 (v1.0.0) |
| SCI-03 | Datos sintéticos | data/ | Configuración y medición | BL-1 (v1.0.0) |
| SCI-04 | Documentación | docs/ | Product Owner | BL-0 → BL-1 |
| SCI-05 | Dependencias y configuración | requirements.txt, .gitignore, README.md | Configuración y medición | BL-1 (v1.0.0) |

## Convenciones
- Ramas: `main`, `feature/GH-XX-descripcion`, `fix/GH-XX-descripcion`.
- Commits: `tipo(GH-XX): mensaje` (feat, fix, test, docs, chore).
- PR: ticket asociado, pruebas ejecutadas y al menos una revisión de otro integrante; solo se integra con pytest aprobado.
- Líneas base: BL-0 (estructura inicial) y BL-1 (tag anotado v1.0.0).

## Registro de cambios
| Ticket | Motivo | SCI afectados | Riesgo / impacto | Decisión |
|---|---|---|---|---|
| GH-01 | Registro de lotes | src/produccion.py, tests/test_produccion.py | Alto | Aprobado |
| GH-02 | Indicadores | src/calidad.py, src/produccion.py, tests/test_calidad.py, tests/test_produccion.py | Medio | Aprobado |
| GH-03 | Detector IA | src/detector_ia.py, tests/test_detector_ia.py, data/lotes_ejemplo.csv, requirements.txt | Alto | Aprobado con advertencia |
