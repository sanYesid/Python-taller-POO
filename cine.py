#CODIGO CINee

class Asiento:
    def __init__(self, numero):
        self.numero = numero      # número del asiento
        self.ocupado = False      # todos los asientos inician libres

    def reservar(self):
        if not self.ocupado:      # si está libre
            self.ocupado = True   # lo ocupamos
            return True
        else:
            return False          # ya estaba ocupado


class Sala:
    def __init__(self, capacidad):
        # vector (lista) de objetos Asiento
        self.asientos = [Asiento(i+1) for i in range(capacidad)]

    def mostrar_asientos(self):
        for asiento in self.asientos:
            estado = "Ocupado" if asiento.ocupado else "Libre"
            print(f"Asiento {asiento.numero}: {estado}")

    def reservar_asiento(self, numero):
        if numero < 1 or numero > len(self.asientos):
            print("Número inválido ")
            return False
        return self.asientos[numero-1].reservar()


# -------- PROGRAMA PRINCIPAL --------
if __name__ == "__main__":
    capacidad= int(input("Asientos de la sala de cine : "))
    sala = Sala(capacidad)  # Sala con 5 asientos (puedes cambiar el número)

    while True:
        print("\n--- ESTADO DE LA SALA ---")
        sala.mostrar_asientos()

        try:
            numero = int(input("\nNúmero de asiento a reservar (0 para salir): "))
        except ValueError:
            print("⚠️ Debes ingresar un número.")
            continue

        if numero == 0:
            print("Saliendo del sistema de reservas. ")
            break

        if sala.reservar_asiento(numero):
            print(f"Asiento {numero} reservado con éxito ")
        else:
            print(f"Asiento {numero} no se pudo reservar ")



#CODIGO FISBUS --------------------------------------------
class Fizzbuzz:

    def __init__(self, limite):
        self.limite=limite

    def fisbus(self,numero):
        if numero %3==0 and numero %5==0:
            return "FizzBuzz"
        elif numero %3==0:
            return "Fizz"
        elif numero %5==0:
            return "Buzz"
        else:
            return numero
        
    def juego(self):
        for i in range(1,self.limite+1):
            print(self.fisbus(i))


fissbuss= Fizzbuzz(100)
fissbuss.juego()



#CODIGO CALCULADORA--------------------------------------------------
class Calculadora:
    def __init__(self):
        pass  

    def sumar(self, a, b):
        return a + b

    def restar(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Error: División por cero"


# ==== PROGRAMA PRINCIPAL ====
calc = Calculadora()

while True:
    print("\n--- CALCULADORA SIMPLE ---")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")

    opcion = input("Elige una opción (1-5): ")

    if opcion == "5":
        print("¡Hasta luego!")
        break  # salimos del bucle

    # pedir números al usuario
    num1 = float(input("Ingresa el primer número: "))
    num2 = float(input("Ingresa el segundo número: "))

    if opcion == "1":
        print("Resultado:", calc.sumar(num1, num2))
    elif opcion == "2":
        print("Resultado:", calc.restar(num1, num2))
    elif opcion == "3":
        print("Resultado:", calc.multiplicar(num1, num2))
    elif opcion == "4":
        print("Resultado:", calc.dividir(num1, num2))
    else:
        print("Opción inválida, intenta de nuevo.")




#CODIGO TEMPERATURA ---------------------------------------------

class Temperatura:
    def __init__(self, valor):
        self.temperatura = valor  

    def controTem(self):
        if self.temperatura < 10:
            return "Calefactor activau"
        elif 10 <= self.temperatura <= 25:
            return "Nolmal"
        else:
            return "Ventilador activau"
        

class Invernadero:
    def __init__(self):
        print("Sistema de Invernadero iniciado")

    def simulacion(self):
        while True:
            print("\n--- MENÚ ---")
            print("1. Lectura sensor")
            print("0. Salir")

            opcion = int(input("Ingrese opción: "))

            if opcion == 0:
                print("Chao ")
                break
            elif opcion == 1:
                numTem = int(input("Ingrese temperatura medida: "))
                temp = Temperatura(numTem)   
                print(temp.controTem()) 
                print("Pasaron 5 segundo ")     
            else:
                print("Opción inválida")

invelnadero=Invernadero()
invelnadero.simulacion()


#CODIGO INTRUSOS ---------------------------------------------
class SistemaSeguridad:
    def __init__(self):
        self.sensores = [False, False, False]  # vector con 3 sensores
        self.alarma_activada = False           # por defecto apagada
        self.noche = True                      # asumimos que es de noche

    def configurar_sensores(self):
        """Pedir al usuario el estado de cada sensor"""
        for i in range(3):
            entrada = int(input(f"Ingrese estado del sensor {i+1} (1 = movimiento, 0 = nada): "))
            self.sensores[i] = True if entrada == 1 else False

    def verificar_intruso(self):
        """Verifica si se debe activar la alarma"""
        if not self.alarma_activada:
            return "La alarma está desactivada."

        movimientos = sum(self.sensores)  # cuenta cuántos sensores detectan movimiento
        if movimientos >= 2 and self.noche:
            return "⚠️ Intruso detectado → ¡ALARMA ACTIVADA!"
        else:
            return "Todo en calma."

    def mostrar_sensores(self):
        estados = ["ON" if s else "OFF" for s in self.sensores]
        print(f"Sensores: {estados}")


# ==== PROGRAMA PRINCIPAL ====
sistema = SistemaSeguridad()

while True:
    print("\n--- MENÚ SISTEMA DE SEGURIDAD ---")
    print("1. Activar alarma")
    print("2. Desactivar alarma")
    print("3. Ingresar lecturas sensores")
    print("0. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "0":
        print("Saliendo del sistema de seguridad...")
        break
    elif opcion == "1":
        sistema.alarma_activada = True
        print(" Alarma activada")
    elif opcion == "2":
        sistema.alarma_activada = False
        print(" Alarma desactivada")
    elif opcion == "3":
        sistema.configurar_sensores()
        sistema.mostrar_sensores()
        print(sistema.verificar_intruso())
    else:
        print("Opción inválida")


#CODIGO LUCES ---------------------------
class ControlLuces:
    def __init__(self):
        self.noche = True       
        self.movimiento = False
        self.luces = False

    def verificar_luces(self):
        """Encender o apagar luces según condiciones"""
        if self.noche and self.movimiento:
            self.luces = True
        else:
            self.luces = False

    def mostrar_estado(self):
        estado = "ENCENDIDAS " if self.luces else "APAGADAS "
        print(f"\nEs de noche: {self.noche} | Movimiento: {self.movimiento} | Luces: {estado}")


# ==== PROGRAMA PRINCIPAL ====
sistema = ControlLuces()

while True:
    print("\n--- MENÚ CONTROL DE LUCES ---")
    print("1. Cambiar a Día")
    print("2. Cambiar a Noche")
    print("3. Activar movimiento")
    print("4. Desactivar movimiento")
    print("5. Verificar luces (simulación de 10s)")
    print("0. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "0":
        print("Saliendo del sistema domótico...")
        break
    elif opcion == "1":
        sistema.noche = False
        print("Se ha configurado a Día.")
    elif opcion == "2":
        sistema.noche = True
        print("Se ha configurado a Noche.")
    elif opcion == "3":
        sistema.movimiento = True
        print("Movimiento detectado.")
    elif opcion == "4":
        sistema.movimiento = False
        print("Sin movimiento.")
    elif opcion == "5":
        sistema.verificar_luces()
        sistema.mostrar_estado()
    else:
        print("Opción inválida.")


#CODIGO AIRE -------------------------------
class Sensor:
    def __init__(self, tipo, valor=0):
        self.tipo = tipo        # "Temperatura" o "Humedad"
        self.valor = valor      # valor actual del sensor

    def actualizar(self, nuevo_valor):
        self.valor = nuevo_valor


class AireAcondicionado:
    def __init__(self, sensor_temp, sensor_hum):
        self.sensor_temp = sensor_temp
        self.sensor_hum = sensor_hum
        self.encendido = False

    def verificar_estado(self):
        """Decidir si el aire se enciende o apaga según los sensores"""
        temperatura = self.sensor_temp.valor
        humedad = self.sensor_hum.valor

        if (temperatura > 28 and humedad > 60) or temperatura > 30:
            self.encendido = True
        else:
            self.encendido = False

    def mostrar_estado(self):
        estado = "ENCENDIDO ❄️" if self.encendido else "APAGADO "
        print(f"\nTemperatura: {self.sensor_temp.valor}°C | Humedad: {self.sensor_hum.valor}% | Aire: {estado}")


# ==== PROGRAMA PRINCIPAL ====
sensor_temp = Sensor("Temperatura", 25)
sensor_hum = Sensor("Humedad", 50)
sistema = AireAcondicionado(sensor_temp, sensor_hum)

while True:
    print("\n--- MENÚ AIRE ACONDICIONADO ---")
    print("1. Ingresar nueva temperatura")
    print("2. Ingresar nueva humedad")
    print("3. Verificar estado del aire")
    print("0. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "0":
        print("Saliendo del sistema de aire acondicionado...")
        break
    elif opcion == "1":
        temp = int(input("Ingrese la temperatura (°C): "))
        sensor_temp.actualizar(temp)
    elif opcion == "2":
        hum = int(input("Ingrese la humedad (%): "))
        sensor_hum.actualizar(hum)
    elif opcion == "3":
        sistema.verificar_estado()
        sistema.mostrar_estado()
    else:
        print("Opción inválida.")


#CODIGO TIENDA ----------------------------------------------------------------
class ControlAcceso:
    def __init__(self, tiene_membresia=False, es_empleado=False):
        self.tiene_membresia = tiene_membresia
        self.es_empleado = es_empleado

    def verificar_acceso(self, horario_abierto):
        if (self.tiene_membresia and horario_abierto) or self.es_empleado:
            return True
        else:
            return False


# ==== PROGRAMA PRINCIPAL ====
while True:
    print("\n--- MENÚ CONTROL DE ACCESO ---")
    print("1. Cliente con membresía")
    print("2. Cliente sin membresía")
    print("3. Empleado")
    print("0. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "0":
        print("Saliendo del sistema de control de acceso...")
        break
    elif opcion == "1":
        persona = ControlAcceso(tiene_membresia=True, es_empleado=False)
    elif opcion == "2":
        persona = ControlAcceso(tiene_membresia=False, es_empleado=False)
    elif opcion == "3":
        persona = ControlAcceso(es_empleado=True)
    else:
        print("Opción inválida.")
        continue

    abierta = input("¿La tienda está abierta? (s/n): ").lower()
    horario_abierto = (abierta == "s")

    if persona.verificar_acceso(horario_abierto):
        print(" Acceso PERMITIDO")
    else:
        print(" Acceso DENEGADO")



