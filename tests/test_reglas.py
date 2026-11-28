from logica import cargar, resumen_rendimiento


def test_sin_datos_el_resumen_da_cero():
    vacio = cargar().iloc[0:0]
    assert resumen_rendimiento(vacio)["registros"] == 0
    assert resumen_rendimiento(vacio)["puntos_promedio"] == 0.0
