# Bitácora de IA

Esta bitácora registra cómo trabajaste con el agente durante el laboratorio: qué le pediste, qué propuso, qué decidiste y cómo lo comprobaste. No se evalúa cuánto código escribió la IA, sino tu criterio: por qué aceptaste, rechazaste o ajustaste cada propuesta. Agrega una entrada por cada paso del laboratorio, otra cada vez que deshagas un cambio del agente y otra por cada error que detectes.

## Plantilla

Copia este bloque para cada entrada nueva:

```markdown
### Entrada N

- **Fecha:** AAAA-MM-DD
- **Paso del laboratorio:** (por ejemplo: memoria del proyecto, plan, RED de devolver, GREEN de devolver, error detectado)
- **Prompt clave (literal):**
  > Pega aquí el prompt exacto que usaste.
- **Qué propuso el agente:** resumen en una o dos líneas.
- **Decisión:** aceptado / rechazado / ajustado. Por qué: ...
- **Cómo lo verifiqué:** tests (`python -m pytest`), reporte (`python reporte.py`), lectura del cambio...
```

## Ejemplo

### Entrada 1

- **Fecha:** el día del laboratorio
- **Paso del laboratorio:** memoria del proyecto (`/init`)
- **Prompt clave (literal):**
  > /init
- **Qué propuso el agente:** creó `AGENTS.md` con un resumen del proyecto, cómo ejecutarlo y una descripción de los archivos.
- **Decisión:** ajustado. Quité la descripción archivo por archivo, porque el agente la puede deducir leyendo el código. Agregué lo que no puede adivinar: que `catalogo.py` y `reporte.py` no se modifican, que los mensajes de error deben ser exactamente los del docstring y que nunca se cambia un test solo para que pase.
- **Cómo lo verifiqué:** leí el archivo completo antes de guardarlo y comprobé que los comandos que menciona funcionan: `python -m pytest` pasa los tests que vienen con el proyecto y `python reporte.py` muestra la tabla.

## Entradas

### Entrada 1

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** memoria del proyecto (revisión de `AGENTS.md`)
- **Prompt clave (literal):**
  > /init
- **Qué propuso el agente:** OpenCode leyó el `README.md` y los archivos del proyecto y creó `AGENTS.md`. El archivo remite al `README.md` como fuente de verdad si algo no coincide y tiene cuatro secciones: **Comandos** (`python -m pytest`, cómo correr un test, `python reporte.py`, que `prestamos.json` no se commitea y que no hay linter ni dependencias aparte de pytest), **Reglas no negociables** (solo biblioteca estándar, no tocar `catalogo.py` ni `reporte.py`, céntimos enteros, mensajes exactos del docstring, no cambiar tests y corregir los bugs del código provisto en su origen), **Flujo de trabajo** (TDD por función con commits `test: ... (RED)` / `feat:` / `fix:`, funciones pendientes, estilo de los tests y uso de `ai-log.md`) y **Arquitectura** (`prestamos.py` opera en memoria, `catalogo.py` persiste, y la regla de préstamo activo y de `dias_de_atraso`).
- **Decisión:** aceptado sin cambios. Por qué: `AGENTS.md` ya incluye lo que el agente no puede adivinar leyendo el código: los comandos (`python -m pytest`, un test aislado, `python reporte.py`, y el aviso de que `prestamos.json` no se commitea), que `catalogo.py` y `reporte.py` no se tocan, solo biblioteca estándar (pytest solo para tests), mensajes de `ValueError` exactos del docstring, dinero en céntimos enteros, no cambiar tests para que pasen y corregir los errores del código provisto en su origen con RED + `fix:`. Además fija el flujo TDD con los nombres de commit esperados. No tiene descripción archivo por archivo ni consejos genéricos. Las dos líneas de arquitectura se quedan porque dejan claro que la regla de `dias_de_atraso` sale del docstring (0 si se devuelve en la fecha límite o antes) y no de lo que hace el código hoy.
- **Cómo lo verifiqué:** leí `AGENTS.md` completo y lo comparé punto por punto con la checklist del `README.md`; `python -m pytest` → `10 passed`; `python reporte.py` muestra la tabla con `pendiente` en «Días de atraso» y «Multa», y `prestamos.json` sigue ignorado por `.gitignore` (no aparece en `git status`). Al leer `prestamos.py` noté que `dias_de_atraso` devuelve un día de más desde la fecha límite (límite día 16: devolución día 16 → 1 en vez de 0; día 17 → 2 en vez de 1, según su docstring); queda anotado para tratarlo con su test RED y un `fix:` en el paso de `calcular_multa`.

## Declaración de uso de IA

Completa esta sección al final del examen:

- **Modelo y proveedor:** (por ejemplo: el modelo y el servicio que usaste en OpenCode)
- **Qué hizo la IA:** ...
- **Qué hice yo:** ...
