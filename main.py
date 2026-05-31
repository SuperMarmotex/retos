
from menu import mostrar_menu
from validador_de_acceso2 import validar_acceso
from tabla_de_multiplicar2 import generar_tabla_multiplicar
from automatizacion_negocio2 import calcular_descuento_compra

    
def ejecutar_sistema():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")
        
        if opcion == "1":
                    
           print("VALIDADOR DE ACCESO")
           nombre = input("Nombre: ")
           edad = int(input("Edad: "))
           membresia = input("Membresia (VIP / Basico): ")
           permitido, reporte = validar_acceso(nombre, edad, membresia)
           if permitido:
               print(f"Exito!!! {reporte}")

        elif opcion == "2":
            print("\n--- Módulo: Generador de Tablas ---")
            num = int(input("¿Qué tabla desea calcular? "))
            # Llamada y desempaquetado de tupla
            lineas, suma = generar_tabla_multiplicar(num)
            for l in lineas: print(l)
            print(f"Total acumulado: {suma}")

        elif opcion == "3":
            print("\n--- Módulo: Cálculo de Descuentos ---")
            monto = float(input("Monto de compra: "))
            frec = input("¿Es frecuente? (s/n): ")
            # Llamada y desempaquetado de tupla (3 valores)
            pct, ahorro, total = calcular_descuento_compra(monto, frec)
            print(f"Descuento aplicado: {pct*100}% | Ahorro: {ahorro} | Pago final: {total}")

        elif opcion == "4":
            print("Saliendo del sistema... ¡Hasta luego!")
            break
        
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    ejecutar_sistema()
