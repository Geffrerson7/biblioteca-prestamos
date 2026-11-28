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

### Entrada 2

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** plan (agente Plan) para `devolver` y `calcular_multa` con TDD
- **Prompt clave (literal):**
  > Quiero implementar `devolver` y `calcular_multa` de `prestamos.py` con TDD, una función a la vez. Propón un plan: para cada función, qué tests escribirías (uno por cada regla del docstring, incluidos los casos límite) y en qué orden. No escribas código todavía.

  Prompt de ajuste:
  > Acepto el plan con estos ajustes: 1) en todos los tests de error usa `match` anclado con `^...$` para que el mensaje sea exacto; 2) no cambies la firma del helper `prestamo(...)`: crea el préstamo con él y sobrescribe `fecha_limite` y `devuelto` dentro del test; 3) después de `feat: devolver`, los días de atraso del reporte saldrán con el error (Lucía 1, Carlos 2, Rosa 33): eso es lo esperado hasta el `fix:`; 4) el `fix:` de `dias_de_atraso` se hace porque contradice su docstring, no para completar commits. No escribas código todavía.
- **Qué propuso el agente:** un plan en dos fases. **Fase 1, `devolver`:** 6 tests (guarda la fecha y devuelve el préstamo, muta el dict de la lista, id inexistente, lista vacía, ya devuelto sin sobrescribir la fecha y que solo cambia el préstamo pedido), y después los commits `test: devolver (RED)` y `feat: devolver`. **Fase 2, `calcular_multa`:** primero 2 tests de los límites de `dias_de_atraso` (en la fecha límite → 0, un día después → 1), que demuestran el error del código provisto, con los commits `test: dias_de_atraso (RED)` y `fix: dias_de_atraso`. Luego 8 tests de la multa (sin devolver da error, en la fecha límite y antes → 0, 1 día → 50, 3 días → 150, 19 días → 950, 20 días → 1000, 30 días → 1000, más un `isinstance(multa, int)`), con los commits `test: calcular_multa (RED)` y `feat: calcular_multa`. Deja `renovar` fuera e incluye la tabla esperada de `reporte.py`.
- **Decisión:** ajustado. **Acepté:** el orden, porque corregir `dias_de_atraso` antes del RED de `calcular_multa` evita compensar el error dentro de la multa y no hace falta `git stash`. También los casos límite del tope (950/1000/1000), que salen del docstring (50 por día, máximo 1000), y el test de mutación, porque `reporte.py` lee `prestamo["devuelto"]` desde la referencia que devolvió `prestar`. **Corregí:** (1) dice "ValueError exacto", pero `pytest.raises(match=...)` usa `re.search`: "No existe el préstamo 7" también coincidiría con "...préstamo 70", así que pedí anclar con `^...$`. (2) El helper `prestamo(...)` tiene `fecha_limite` fija en 2026-11-03 y el plan usa 11-10, así que pedí sobrescribir los campos en el test en vez de cambiar la firma del helper. (3) Decía que tras `feat: devolver` el reporte "ya muestra números" como si fuera la verificación, pero esos números salen con el error, y lo dejé explícito. **Rechacé:** que el `fix:` sirva para llegar a 6 commits ("si el error no existiera habría que añadir `renovar`"). El repo ya tiene 2 commits, y el `fix:` se hace porque el código contradice el docstring. El plan no propone tocar `catalogo.py` ni `reporte.py` ni agregar dependencias.
- **Cómo lo verifiqué:** comparé cada test del plan con los docstrings de `devolver`, `calcular_multa` y `dias_de_atraso` en `prestamos.py`. Revisé `test_prestamos.py`: los tests actuales de `dias_de_atraso` solo cubren devoluciones antes de la fecha límite, por eso el error no se ve y corregirlo no rompe ningún test existente. Calculé a mano las fechas de los casos límite (11-10 + 19 = 11-29, + 20 = 11-30, + 30 = 12-10) y la fila de Rosa en `reporte.py` (10-05 + 14 = 10-19; hasta 11-20 son 32 días → 1600, tope 1000 = S/ 10.00). Con `git log --oneline` confirmé que ya hay 2 commits.
- **Respuesta al ajuste:** OpenCode aceptó los cuatro ajustes sin tocar archivos. Agregó criterios de aceptación (los 10 tests originales sin cambios, `match` anclado, helper intacto, `calcular_multa` reutiliza `dias_de_atraso`) y la tabla intermedia del reporte (Lucía 1, Carlos 2, Rosa 33) junto a la final. Corregí una interpretación demasiado literal: decía que asignaría `devuelto` después de crear el dict "para cumplir el ajuste", pero el ajuste solo prohibía cambiar la firma del helper. Para `devuelto` se usa el parámetro `devuelto=` que el helper ya tiene, como el test existente `test_prestar_un_libro_devuelto_se_puede_volver_a_prestar`, y solo `fecha_limite` se sobrescribe en el test.

### Entrada 3

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** RED de `devolver`
- **Prompt clave (literal):**
  > Escribe en test_prestamos.py los tests 1–6 de devolver del plan acordado, con el mismo estilo que los tests de prestar y match anclado ^...$ en los errores. Para préstamos ya devueltos usa el parámetro devuelto= del helper prestamo(...). Actualiza el import. No modifiques prestamos.py ni los tests existentes.

  Prompt de ajuste:
  > En test_devolver_actualiza_solo_el_prestamo_pedido cambia assert devuelto == prestamos[1] por assert devuelto is prestamos[1]. No toques nada más.
- **Qué propuso el agente:** agregó al final de `test_prestamos.py` los 6 tests del plan (guarda la fecha y devuelve el préstamo, muta el dict de la lista, id inexistente, lista vacía, ya devuelto y actualiza solo el préstamo pedido) y añadió `devolver` al import. Usó `match` anclado en los errores y `devuelto=` del helper, y no tocó `prestamos.py` ni los tests existentes. Con el segundo prompt cambió solo esa aserción.
- **Decisión:** ajustado. Por qué: los tests cubrían las reglas del docstring, pero `test_devolver_actualiza_solo_el_prestamo_pedido` comparaba con `devuelto == prestamos[1]`, y con `==` también pasaría una función que devolviera una copia. Lo cambié a `is` para exigir que `devolver` devuelva el mismo dict de la lista, que es lo que necesita `reporte.py`.
- **Cómo lo verifiqué:** revisé `git diff test_prestamos.py`: solo cambia la línea del import y se agregan los 6 tests al final, con los tests existentes y la firma del helper intactos. `python -m pytest` da `6 failed, 10 passed` y los 6 fallan con `NotImplementedError: devolver`, no por una aserción mal escrita. Después del ajuste confirmé que la línea dice `assert devuelto is prestamos[1]` y que el diff no cambió en nada más.

### Entrada 4

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** GREEN de `devolver`
- **Prompt clave (literal):**
  > Implementa `devolver` en `prestamos.py` para que pasen los tests. No modifiques los tests.
- **Qué propuso el agente:** implementó `devolver` buscando el préstamo por id con un `for … else`. Si no lo encuentra lanza `ValueError(f"No existe el préstamo {id_prestamo}")` y, si ya tiene `devuelto`, lanza `ValueError(f"El préstamo {id_prestamo} ya fue devuelto")`. En el caso normal asigna la fecha al mismo dict de la lista y lo devuelve. No tocó los tests.
- **Decisión:** aceptado. Por qué: cumple las tres reglas del docstring con los mensajes exactos, comprueba "ya devuelto" antes de escribir (no pisa la fecha original) y modifica el dict en vez de reemplazarlo, que es lo que necesita `reporte.py`. El `for … else` es poco común, pero es correcto. Pasarlo a `next(...)` o a una función auxiliar sería un refactor sin un test que lo pida, así que no lo cambié. Si implemento `renovar`, que necesita la misma búsqueda, lo extraeré en un commit `refactor:` aparte.
- **Cómo lo verifiqué:** `git diff` mostró que solo cambió el cuerpo de `devolver` en `prestamos.py`. `python -m pytest` → `16 passed`. `python reporte.py` mostró en «Días de atraso» Ana 0, Lucía 1, Carlos 2 y Rosa 33, con la multa en `pendiente`. Lucía (devolvió en la fecha límite) debería tener 0, Carlos 1 y Rosa 32: es el error de `dias_de_atraso` que ya había detectado, no de `devolver`, y se corrige en el siguiente paso con test RED + `fix:`. `prestamos.json` no aparece en `git status`. Commit: `feat: devolver`.

### Entrada 5

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** error detectado en `dias_de_atraso` (RED)
- **Prompt clave (literal):**
  > Escribe en test_prestamos.py los tests 7 y 8 del plan: test_dias_de_atraso_en_la_fecha_limite_es_0 (límite 2026-11-10, devolución 2026-11-10 → 0) y test_dias_de_atraso_un_dia_despues_es_1 (límite 2026-11-10, devolución 2026-11-11 → 1). Los valores salen del docstring. No modifiques prestamos.py ni los tests existentes.
- **Qué propuso el agente:** agregó al final de `test_prestamos.py` los dos tests, que llaman directamente a `dias_de_atraso` con fechas, igual que los dos tests de `dias_de_atraso` que ya traía el proyecto. No tocó `prestamos.py`.
- **Decisión:** aceptado. Por qué: los valores esperados salen del docstring ("0 si se devuelve en la fecha límite o antes"; "límite día 10, devolución día 11 -> 1"), no de lo que devuelve el código. Los tests que traía el proyecto solo probaban devoluciones antes de la fecha límite, por eso el error no se veía. El error estaba a la vista en el reporte después de `feat: devolver`: Lucía, que devolvió en la fecha límite, salía con 1 día de atraso, y Carlos con 2 en vez de 1. Lo corrijo en su origen (`dias_de_atraso`) y no lo compenso dentro de `calcular_multa`.
- **Cómo lo verifiqué:** `git diff --stat` muestra solo 8 líneas nuevas en `test_prestamos.py`. `python -m pytest` → `2 failed, 16 passed`. Los dos fallan por la aserción (`assert 1 == 0` y `assert 2 == 1`), no por `NotImplementedError`: demuestran el error del código provisto. Commit: `test: dias_de_atraso (RED)`.

### Entrada 6

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** corrección del error en `dias_de_atraso` (`fix:`)
- **Prompt clave (literal):**
  > Corrige dias_de_atraso en prestamos.py para que cumpla su docstring y pasen los tests. No modifiques los tests ni ninguna otra función.
- **Qué propuso el agente:** cambió dos líneas de `dias_de_atraso`: la comparación pasó de `<` a `<=` (devolver en la fecha límite da 0) y quitó el `+ 1` del cálculo de días.
- **Decisión:** aceptado. Por qué: es la corrección mínima y en el origen. Ahora cumple el docstring ("0 si se devuelve en la fecha límite o antes"; "límite día 10, devolución día 11 -> 1") sin tocar los tests ni compensar nada dentro de `calcular_multa`.
- **Cómo lo verifiqué:** `git show HEAD` muestra que solo cambian esas 2 líneas de `prestamos.py`. `python -m pytest` → `18 passed`: los dos tests RED pasan y los 16 anteriores siguen en verde. `python reporte.py` ahora muestra Ana 0, Lucía 0, Carlos 1 y Rosa 32, los valores que había calculado a mano a partir del docstring. Commit: `fix: dias_de_atraso`.

### Entrada 7

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** RED de `calcular_multa`
- **Prompt clave (literal):**
  > Escribe en `test_prestamos.py` los tests 9–16 de `calcular_multa` del plan acordado, con `match` anclado `^...$` en el error y `assert isinstance(multa, int)` en el de 1 día. Crea el préstamo con el helper `prestamo(...)` usando `devuelto=` y sobrescribe `fecha_limite` dentro del test. Actualiza el import. No modifiques `prestamos.py` ni los tests existentes.
- **Qué propuso el agente:** agregó 8 tests de `calcular_multa` y añadió `calcular_multa` al import: sin devolver da error, en la fecha límite → 0, antes → 0, 1 día → 50 (y es `int`), 3 días → 150, 19 días → 950, 20 días → 1000 y 30 días → 1000. Todos usan fecha límite 2026-11-10.
- **Decisión:** aceptado. Por qué: cubre cada regla del docstring (el error con su mensaje exacto, 50 céntimos por día y el máximo de 1000) y los casos límite: la fecha límite, heredada de `dias_de_atraso`, y el tope (justo debajo, exacto y superado). Los valores esperados salen del docstring y no de lo que devuelve el código, y el `isinstance(multa, int)` protege la regla de céntimos enteros.
- **Cómo lo verifiqué:** en `git diff` solo cambia el import y se agregan los 8 tests al final, con los tests existentes y `prestamos.py` intactos. Calculé las fechas a mano: 11-10 + 19 = 11-29, + 20 = 11-30, + 30 = 12-10. `python -m pytest` → `8 failed, 18 passed`, y los 8 fallan con `NotImplementedError: calcular_multa`. Commit: `test: calcular_multa (RED)`.

### Entrada 8

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** GREEN de `calcular_multa`
- **Prompt clave (literal):**
  > Implementa `calcular_multa` en `prestamos.py` para que pasen los tests, reutilizando `dias_de_atraso` y las constantes `MULTA_POR_DIA` y `MULTA_MAXIMA`. No modifiques los tests ni ninguna otra función.
- **Qué propuso el agente:** si `devuelto` es `None`, lanza `ValueError(f"El préstamo {prestamo['id']} no ha sido devuelto")`. Si no, calcula los días con `dias_de_atraso` y devuelve `min(dias * MULTA_POR_DIA, MULTA_MAXIMA)`.
- **Decisión:** aceptado. Por qué: cumple el docstring con el mensaje exacto, reutiliza `dias_de_atraso` (ya corregida) en vez de repetir la fórmula, no compensa nada y trabaja solo con enteros (céntimos), sin floats. Usa las constantes del módulo en vez de escribir 50 y 1000 a mano.
- **Cómo lo verifiqué:** `git diff` mostró que solo cambió el cuerpo de `calcular_multa`. `python -m pytest` → `26 passed`. `python reporte.py` muestra Ana S/ 0.00, Lucía S/ 0.00, Carlos S/ 0.50 y Rosa S/ 10.00 (32 días → 1600, con tope 1000), igual que la tabla que había calculado a mano en el plan. `git diff 451250a -- catalogo.py reporte.py` no muestra cambios y `prestamos.json` no aparece en `git status`. Commit: `feat: calcular_multa`.

## Declaración de uso de IA

- **Modelo y proveedor:** DeepSeek V4 Flash (gratuito) en OpenCode como agente principal, con los agentes Plan y Build. Claude Code (Claude Opus 5.5, Anthropic) como apoyo para revisar y verificar.
- **Qué hizo la IA:** OpenCode generó `AGENTS.md` con `/init`, propuso el plan TDD, escribió los tests de `devolver`, `dias_de_atraso` y `calcular_multa` e implementó `devolver`, `calcular_multa` y el `fix:` de `dias_de_atraso`. Claude Code revisó `AGENTS.md` contra el README, criticó el plan, verificó los diffs y las salidas de `python -m pytest` y `python reporte.py` en cada paso, propuso los ajustes (`match` anclado, `is` en vez de `==`, no cambiar la firma del helper), redactó las entradas de esta bitácora y enmendó algunos commits para incluirlas.
- **Qué hice yo:** dirigí cada paso con los prompts, decidí qué aceptar, ajustar o rechazar del plan y de cada cambio, comprobé que cada RED fallara por la razón correcta (`NotImplementedError` o la aserción del error de `dias_de_atraso`) y que el reporte coincidiera con los valores calculados desde los docstrings, e hice los commits en orden RED → GREEN.
