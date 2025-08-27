
class saludo:
    #metodo contructor 
    #se inicializa objeto 

    def __init__(self, datoTexto):
        self.mensaje=datoTexto
    

    def get_mensaje(self):
        return self.mensaje
    
    def set_mensaje(self, mensaje):
        self.mensaje = mensaje

    def tomaNombreUsuario(self):
        nombre = input("Ingrese nombre usuario :")
        return nombre
    
    def hacer_mensaje(self,nombreUsuario):
        self.mensaje = "Hola usuario " + nombreUsuario
        self.imprimir_mensaje(self.mensaje)

    def imprimir_mensaje(self,mensaje):
        print(mensaje)
    

#---------------------------------------------------------------------------
texto = "Hola usuario"
object_mesaje= saludo(texto)
nombre =object_mesaje.tomaNombreUsuario()
object_mesaje.hacer_mensaje(nombre)

