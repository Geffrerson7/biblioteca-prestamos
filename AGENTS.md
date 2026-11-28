# AGENTS.md

Enunciado y restricciones completas en `README.md`; si algo aquí no coincide, manda el README.

## Comandos

- Todos los tests: `python -m pytest`
- Un test: `python -m pytest test_prestamos.py::test_nombre -q`
- Verificación manual: `python reporte.py` (imprime la tabla y reescribe `prestamos.json`, que está en `.gitignore`: no commitearlo). Una columna `pendiente` significa que esa función aún no está implementada.
- No hay linter, formatter, typecheck ni dependencias que instalar más allá de pytest.

## Reglas no negociables

- Solo biblioteca estándar; `pytest` solo para tests. No agregar dependencias.
- No modificar `catalogo.py` ni `reporte.py`.
- Dinero siempre en céntimos enteros (`50` = S/ 0.50); nunca floats.
- Los `ValueError` deben llevar exactamente el mensaje del docstring correspondiente (incluidos acentos y el id interpolado).
- Nunca cambiar un test para que pase. Los valores esperados se derivan del docstring, no de lo que devuelve el código.
- El código provisto puede tener errores. Si un test derivado del docstring falla, corrige la función en su origen (test RED + commit aparte), no el test ni otra función que lo compense.

## Flujo de trabajo

- TDD por función: primero los tests (deben fallar con `NotImplementedError`), commit `test: <función> (RED)`; luego la implementación, commit `feat: <función>`. Un bug del código provisto se corrige con `fix: ...` y su test RED previo.
- Se esperan al menos 6 commits y que cada RED preceda a su GREEN (`git log --oneline`).
- Funciones por implementar en `prestamos.py`: `devolver`, `calcular_multa` y, opcional, `renovar`. `prestar` y `dias_de_atraso` ya existen.
- Estilo de tests: un test por regla del docstring, nombres `test_<función>_<caso>`, usando el helper `prestamo(...)` y la constante `HOY` de `test_prestamos.py`.
- `ai-log.md` es parte del entregable: registra cada paso con el prompt literal, la decisión y cómo se verificó.

## Arquitectura

- `prestamos.py` no persiste: opera sobre listas de dicts en memoria y muta el préstamo al devolverlo/renovarlo; `catalogo.py` es la única capa de persistencia.
- Un préstamo está activo mientras `devuelto is None`; `dias_de_atraso` devuelve 0 si la devolución es en la fecha límite o antes.
