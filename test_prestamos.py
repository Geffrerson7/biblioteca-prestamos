"""Tests de prestamos.py. Ejecútalos con: python -m pytest

Estos tests de prestar() y dias_de_atraso() son el modelo: un test por cada
regla del docstring. Escribe los de devolver(), calcular_multa() y renovar()
con el mismo estilo, antes de implementar cada función.
"""

from datetime import date

import pytest

from prestamos import calcular_multa, devolver, dias_de_atraso, prestar

HOY = date(2026, 11, 2)


def prestamo(id_, libro_id, usuario, devuelto=None):
    """Arma un préstamo de ejemplo para los tests."""
    return {
        "id": id_,
        "libro_id": libro_id,
        "usuario": usuario,
        "fecha_prestamo": date(2026, 10, 20),
        "fecha_limite": date(2026, 11, 3),
        "devuelto": devuelto,
        "renovado": False,
    }


def test_prestar_devuelve_el_prestamo_y_lo_pone_al_final():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]
    nuevo = prestar(prestamos, "L2", "Carlos Huamán", HOY)
    assert nuevo == {
        "id": 2,
        "libro_id": "L2",
        "usuario": "Carlos Huamán",
        "fecha_prestamo": HOY,
        "fecha_limite": date(2026, 11, 16),
        "devuelto": None,
        "renovado": False,
    }
    assert prestamos[-1] == nuevo
    assert len(prestamos) == 2


def test_prestar_quita_los_espacios_del_usuario():
    prestamos = []
    nuevo = prestar(prestamos, "L1", "   Ana Quispe  ", HOY)
    assert nuevo["usuario"] == "Ana Quispe"


def test_prestar_usuario_vacio_da_error():
    prestamos = []
    with pytest.raises(ValueError, match="El usuario no puede estar vacío"):
        prestar(prestamos, "L1", "    ", HOY)
    assert prestamos == []


def test_prestar_libro_ya_prestado_da_error():
    prestamos = [prestamo(1, "L7", "Ana Quispe")]
    with pytest.raises(ValueError, match="El libro L7 ya está prestado"):
        prestar(prestamos, "L7", "Carlos Huamán", HOY)
    assert len(prestamos) == 1


def test_prestar_un_libro_devuelto_se_puede_volver_a_prestar():
    prestamos = [prestamo(1, "L7", "Ana Quispe", devuelto=date(2026, 11, 1))]
    nuevo = prestar(prestamos, "L7", "Carlos Huamán", HOY)
    assert nuevo["id"] == 2


def test_prestar_usuario_con_3_prestamos_activos_da_error():
    prestamos = [
        prestamo(1, "L1", "Ana Quispe"),
        prestamo(2, "L2", "Ana Quispe"),
        prestamo(3, "L3", "Ana Quispe"),
    ]
    with pytest.raises(ValueError, match="El usuario ya tiene 3 préstamos activos"):
        prestar(prestamos, "L4", "Ana Quispe", HOY)
    assert len(prestamos) == 3


def test_prestar_en_lista_vacia_usa_el_id_1():
    prestamos = []
    nuevo = prestar(prestamos, "L1", "Ana Quispe", HOY)
    assert nuevo["id"] == 1


def test_prestar_usa_el_id_mas_alto_mas_uno():
    # Los préstamos 2, 3 y 4 se borraron del registro: el id nuevo no debe repetir ninguno.
    prestamos = [
        prestamo(1, "L1", "Ana Quispe"),
        prestamo(5, "L5", "Carlos Huamán"),
    ]
    nuevo = prestar(prestamos, "L9", "Rosa Condori", HOY)
    assert nuevo["id"] == 6


def test_dias_de_atraso_devuelto_un_dia_antes_es_0():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 9)) == 0


def test_dias_de_atraso_devuelto_una_semana_antes_es_0():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 3)) == 0


def test_devolver_guarda_la_fecha_y_devuelve_el_prestamo():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]
    fecha = date(2026, 11, 13)
    devuelto = devolver(prestamos, 1, fecha)
    assert devuelto == {
        "id": 1,
        "libro_id": "L1",
        "usuario": "Ana Quispe",
        "fecha_prestamo": date(2026, 10, 20),
        "fecha_limite": date(2026, 11, 3),
        "devuelto": fecha,
        "renovado": False,
    }
    assert prestamos == [devuelto]
    assert len(prestamos) == 1


def test_devolver_muta_el_dict_de_la_lista():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]
    original = prestamos[0]
    fecha = date(2026, 11, 13)
    devolver(prestamos, 1, fecha)
    assert prestamos[0] is original
    assert original["devuelto"] == fecha


def test_devolver_id_inexistente_da_error():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]
    with pytest.raises(ValueError, match=r"^No existe el préstamo 7$"):
        devolver(prestamos, 7, date(2026, 11, 13))
    assert prestamos == [prestamo(1, "L1", "Ana Quispe")]


def test_devolver_lista_vacia_da_error():
    prestamos = []
    with pytest.raises(ValueError, match=r"^No existe el préstamo 1$"):
        devolver(prestamos, 1, date(2026, 11, 13))
    assert prestamos == []


def test_devolver_ya_devuelto_da_error():
    fecha_original = date(2026, 11, 1)
    prestamos = [prestamo(7, "L7", "Ana Quispe", devuelto=fecha_original)]
    with pytest.raises(ValueError, match=r"^El préstamo 7 ya fue devuelto$"):
        devolver(prestamos, 7, date(2026, 11, 13))
    assert len(prestamos) == 1
    assert prestamos[0]["devuelto"] == fecha_original


def test_devolver_actualiza_solo_el_prestamo_pedido():
    fecha_ya_devuelto = date(2026, 11, 1)
    prestamos = [
        prestamo(1, "L1", "Ana Quispe", devuelto=fecha_ya_devuelto),
        prestamo(2, "L2", "Carlos Huamán"),
        prestamo(3, "L3", "Rosa Condori"),
    ]
    fecha = date(2026, 11, 13)
    devuelto = devolver(prestamos, 2, fecha)
    assert devuelto is prestamos[1]
    assert prestamos[0]["devuelto"] == fecha_ya_devuelto
    assert prestamos[1]["devuelto"] == fecha
    assert prestamos[2]["devuelto"] is None


def test_dias_de_atraso_en_la_fecha_limite_es_0():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 10)) == 0


def test_dias_de_atraso_un_dia_despues_es_1():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 11)) == 1


def test_calcular_multa_sin_devolver_da_error():
    prestamo_activo = prestamo(7, "L7", "Ana Quispe", devuelto=None)
    prestamo_activo["fecha_limite"] = date(2026, 11, 10)
    with pytest.raises(ValueError, match=r"^El préstamo 7 no ha sido devuelto$"):
        calcular_multa(prestamo_activo)


def test_calcular_multa_en_la_fecha_limite_es_0():
    prestamo_devuelto = prestamo(7, "L7", "Ana Quispe", devuelto=date(2026, 11, 10))
    prestamo_devuelto["fecha_limite"] = date(2026, 11, 10)
    assert calcular_multa(prestamo_devuelto) == 0


def test_calcular_multa_antes_de_la_fecha_limite_es_0():
    prestamo_devuelto = prestamo(7, "L7", "Ana Quispe", devuelto=date(2026, 11, 9))
    prestamo_devuelto["fecha_limite"] = date(2026, 11, 10)
    assert calcular_multa(prestamo_devuelto) == 0


def test_calcular_multa_un_dia_de_atraso_es_50():
    prestamo_devuelto = prestamo(7, "L7", "Ana Quispe", devuelto=date(2026, 11, 11))
    prestamo_devuelto["fecha_limite"] = date(2026, 11, 10)
    multa = calcular_multa(prestamo_devuelto)
    assert multa == 50
    assert isinstance(multa, int)


def test_calcular_multa_tres_dias_de_atraso_es_150():
    prestamo_devuelto = prestamo(7, "L7", "Ana Quispe", devuelto=date(2026, 11, 13))
    prestamo_devuelto["fecha_limite"] = date(2026, 11, 10)
    assert calcular_multa(prestamo_devuelto) == 150


def test_calcular_multa_justo_bajo_el_tope_es_950():
    prestamo_devuelto = prestamo(7, "L7", "Ana Quispe", devuelto=date(2026, 11, 29))
    prestamo_devuelto["fecha_limite"] = date(2026, 11, 10)
    assert calcular_multa(prestamo_devuelto) == 950


def test_calcular_multa_en_el_tope_es_1000():
    prestamo_devuelto = prestamo(7, "L7", "Ana Quispe", devuelto=date(2026, 11, 30))
    prestamo_devuelto["fecha_limite"] = date(2026, 11, 10)
    assert calcular_multa(prestamo_devuelto) == 1000


def test_calcular_multa_pasado_el_tope_es_1000():
    prestamo_devuelto = prestamo(7, "L7", "Ana Quispe", devuelto=date(2026, 12, 10))
    prestamo_devuelto["fecha_limite"] = date(2026, 11, 10)
    assert calcular_multa(prestamo_devuelto) == 1000
