import csv
from logica import RUTA_DATOS, cargar, filtrar_registros, resumen_rendimiento


def test_cifra_control_total_por_otro_camino():
    with open(RUTA_DATOS, encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    df = cargar()
    assert len(filas) == 28265
    assert len(df) == len(filas)


def test_cifra_control_equipo_por_otro_camino():
    with open(RUTA_DATOS, encoding="utf-8") as f:
        lal = [r for r in csv.DictReader(f) if r["Tm"] == "LAL"]
    filtrado = filtrar_registros(cargar(), equipo="LAL")
    assert len(lal) == 900
    assert len(filtrado) == len(lal)


def test_filtro_busqueda_texto():
    filtrado = filtrar_registros(cargar(), equipo="LAL", busqueda="bos")
    assert len(filtrado) == 22
    assert set(filtrado["Opp"]) == {"BOS"}


def test_resumen_no_supera_total():
    df = cargar()
    stats = resumen_rendimiento(filtrar_registros(df, equipo="BOS"))
    assert 0 < stats["registros"] <= len(df)
    assert stats["equipos"] == 1
    assert 0 < stats["partidos"] <= stats["registros"]
