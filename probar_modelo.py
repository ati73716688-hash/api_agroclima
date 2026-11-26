
from modelo_sensor import LecturaSensor


def ejecutar_pruebas_unitarias():

    # Prueba de temperatura optima
    lectura_optima = LecturaSensor("LOTE-01", 5.2, 85.0)

    assert lectura_optima.estado_conservacion == "OPTIMO", \
        "Error en rango optimo"

    # Prueba de temperatura elevada
    lectura_calor = LecturaSensor("LOTE-02", 9.1, 78.0)

    assert lectura_calor.estado_conservacion == \
        "ALERTA: RIESGO DE DESCOMPOSICION", \
        "Error alerta calor"

    print(">>> TODAS LAS PRUEBAS UNITARIAS PASARON EXITOSAMENTE <<<")


if __name__ == "__main__":
    ejecutar_pruebas_unitarias()
