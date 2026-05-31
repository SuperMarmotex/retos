def validar_acceso(nombre, edad, membresia):
    es_mayor = edad >= 18
    es_vip = membresia == "vip"
    es_basico = membresia == "basico"
    
    if es_mayor and (es_vip or es_basico):
        permitido = True
        reporte = f"BIENVENIDO {nombre} - usuario {membresia}"
    else:
        permitido = False
        reporte = f"ACCESO DENEGADO PARA {nombre}"
    return permitido, reporte
