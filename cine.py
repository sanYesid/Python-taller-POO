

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
