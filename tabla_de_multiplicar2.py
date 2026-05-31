def generar_tabla_multiplicar(numero, limite=10):
    lineas_reporte = []
    suma_resultados = 0
    for i in range(1, limite + 1):
        resultado = numero * i
        suma_resultados += resultado
        lineas_reporte.append(f"{numero} x {i} = {resultado}")
    return lineas_reporte, suma_resultados