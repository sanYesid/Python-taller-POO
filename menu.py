import time
import random

# 1. Sistema de reservas
def sistema_reservas():
    capacidad = 10
    asientos_disponibles = capacidad
    
    while asientos_disponibles > 0:
        print(f"Asientos disponibles: {asientos_disponibles}")
        reservar = input("¿Desea reservar un asiento? (s/n): ").lower()
        if reservar == 's':
            asientos_disponibles -= 1
            print("Asiento reservado.")
        elif reservar == 'n':
            print("No se realizó ninguna reserva.")
        else:
            print("Opción no válida.")
    print("No quedan asientos disponibles.")

# 2. Juego FizzBuzz
def fizzbuzz():
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

# 3. Calculadora simple
def calculadora():
    while True:
        try:
            num1 = float(input("Ingrese el primer número: "))
            num2 = float(input("Ingrese el segundo número: "))
        except ValueError:
            print("Por favor, ingrese un número válido.")
            continue
        
        operacion = input("Ingrese la operación (suma, resta, multiplicacion, division) o 'salir' para terminar: ").lower()
        
        if operacion == 'salir':
            print("Saliendo de la calculadora.")
            break
        
        if operacion == "suma":
            resultado = num1 + num2
        elif operacion == "resta":
            resultado = num1 - num2
        elif operacion == "multiplicacion":
            resultado = num1 * num2
        elif operacion == "division":
            if num2 == 0:
                print("Error: División por cero no permitida.")
                continue
            resultado = num1 / num2
        else:
            print("Operación no válida.")
            continue
        
        print(f"Resultado: {resultado}")

# 4. Control de Temperatura en un Invernadero
def control_temperatura():
    print("Presiona Ctrl+C para salir del control de temperatura.")
    try:
        while True:
            temperatura = random.uniform(5, 35)  # Simula temperatura entre 5 y 35 °C
            print(f"Temperatura actual: {temperatura:.2f}°C")
            
            if temperatura < 10:
                print("Calefactor activado.")
            elif 10 <= temperatura <= 25:
                print("Sistema inactivo.")
            else:
                print("Ventilador activado.")
            
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nSaliendo del control de temperatura.")

# 5. Detección de Intrusos con Sensores de Movimiento
def deteccion_intrusos():
    alarma_activada = False
    while True:
        print("\n--- Menu de Alarma ---")
        print("1. Activar alarma")
        print("2. Desactivar alarma")
        print("3. Volver al menú principal")
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            alarma_activada = True
            print("Alarma activada.")
        elif opcion == '2':
            alarma_activada = False
            print("Alarma desactivada.")
        elif opcion == '3':
            break
        else:
            print("Opción inválida.")
            continue
        
        try:
            while alarma_activada:
                sensores = [random.choice([True, False]) for _ in range(3)]
                noche = True  # Puedes modificar o pedir la hora real
                sensores_activos = sensores.count(True)
                print(f"Sensores detectan movimiento: {sensores} (Total: {sensores_activos})")
                if sensores_activos >= 2 and noche:
                    print("¡Alarma activada! Intruso detectado.")
                else:
                    print("Alarma desactivada.")
                time.sleep(3)
                
                # Permitir salir del modo alarma con teclado
                if input("Presione Enter para continuar monitoreo o 's' para salir: ").lower() == 's':
                    alarma_activada = False
        except KeyboardInterrupt:
            alarma_activada = False
            print("\nSaliendo del monitoreo de alarma.")

# 6. Control de Luces Automático
def control_luces():
    print("Presiona Ctrl+C para salir del control de luces.")
    try:
        while True:
            es_de_noche = random.choice([True, False])
            hay_movimiento = random.choice([True, False])
            
            print(f"Es de noche: {es_de_noche}, Hay movimiento: {hay_movimiento}")
            if es_de_noche and hay_movimiento:
                print("Luces encendidas.")
            else:
                print("Luces apagadas.")
            
            time.sleep(10)
    except KeyboardInterrupt:
        print("\nSaliendo del control de luces.")

# 7. Control de Aire Acondicionado
def control_aire_acondicionado():
    print("Presiona Ctrl+C para salir del control de aire acondicionado.")
    try:
        while True:
            temperatura = random.uniform(20, 35)
            humedad = random.uniform(40, 80)
            print(f"Temperatura: {temperatura:.2f}°C, Humedad: {humedad:.2f}%")
            
            if (temperatura > 28 and humedad > 60) or (temperatura > 30):
                print("Aire acondicionado encendido.")
            else:
                print("Aire acondicionado apagado.")
            
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nSaliendo del control de aire acondicionado.")

# 8. Control de Acceso a una Tienda
def control_acceso():
    print("Presiona Ctrl+C para salir del control de acceso.")
    try:
        while True:
            tiene_membresia = random.choice([True, False])
            es_empleado = random.choice([True, False])
            horario_atencion = random.choice([True, False])
            
            print(f"Membresía: {tiene_membresia}, Empleado: {es_empleado}, Horario: {horario_atencion}")
            
            if (tiene_membresia and horario_atencion) or es_empleado:
                print("Acceso permitido.")
            else:
                print("Acceso denegado.")
            
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nSaliendo del control de acceso.")

# Menú principal
def menu_principal():
    while True:
        print("\n--- Menú Principal ---")
        print("1. Sistema de Reservas")
        print("2. Juego FizzBuzz")
        print("3. Calculadora Simple")
        print("4. Control de Temperatura en un Invernadero")
        print("5. Detección de Intrusos con Sensores de Movimiento")
        print("6. Control de Luces Automático")
        print("7. Control de Aire Acondicionado")
        print("8. Control de Acceso a una Tienda")
        print("9. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            sistema_reservas()
        elif opcion == '2':
            fizzbuzz()
        elif opcion == '3':
            calculadora()
        elif opcion == '4':
            control_temperatura()
        elif opcion == '5':
            deteccion_intrusos()
        elif opcion == '6':
            control_luces()
        elif opcion == '7':
            control_aire_acondicionado()
        elif opcion == '8':
            control_acceso()
        elif opcion == '9':
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida, intente de nuevo.")

if __name__ == "__main__":
    menu_principal()
