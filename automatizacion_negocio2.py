def calcular_descuento_compra(monto, es_frecuente):
    
    if es_frecuente:
        porcentaje = 0.15
    elif monto > 200:
        porcentaje = 0.10
    elif monto > 100:
        porcentaje = 0.05
    else:
        porcentaje = 0.0
        
    ahorro = monto * porcentaje
    total_final = monto - ahorro
    
    return porcentaje, ahorro, total_final