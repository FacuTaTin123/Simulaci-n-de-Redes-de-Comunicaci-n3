import time, random
#importamos el time y el random
class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.conexiones = []
        self.buffer = []
#creo conexiones que es una lista vacia para que luego se agreguen las conexiones
#y buffer para guardar los mensajes recibidos antes de procesarlos

    def agregar_conexion(self, nodo):
        self.conexiones.append(nodo)
#guarda el nodo en la lista conexiones
    
    def eliminar_conexion(self, nodo):
        self.conexiones.remove(nodo)
        time.sleep(1)
        print('Simulando desconexión y reconexión dinámica…')
#elimina la conexion del nodo y simula una desconexion y reconexion dinamica con un sleep de 1 segundo

    def enviar_mensaje(self, mensaje):
        for nodo in self.conexiones:
            if random.random() < 0.3:
                print('se perdio el mensaje')
            else:
                nodo.recibir_mensaje(mensaje, self.nombre)
#simula la perdida de paquetes con un 30% de probabilidad

    def recibir_mensaje(self, mensaje, nombre):
        print('se recibio el mensaje que esta en el buffer')
        self.buffer.append((mensaje, nombre))
        self.procesar_buffer()
#recibe el mensaje y lo guarda en el buffer

    def procesar_buffer(self):
        while self.buffer:
            mensaje, nombre = self.buffer.pop(0)
            time.sleep(random.uniform(0.5, 2))
            print(f'{self.nombre} proceso el mensaje: "{mensaje}" de {nombre}')
#recibe todos los parametros con delay y printea el mensaje para todos los clientes


servidor = Nodo("Servidor")
cliente1 = Nodo("Cliente 1")
cliente2 = Nodo("Cliente 2")
cliente3 = Nodo("Cliente 3")
cliente4 = Nodo("Cliente 4")
#les da los nombres a el servidor y a los clientes

servidor.agregar_conexion(cliente1)
servidor.agregar_conexion(cliente2)
servidor.agregar_conexion(cliente3)
servidor.agregar_conexion(cliente4)
#crea los clientes y los conecta al servidor

servidor.eliminar_conexion(cliente4)
#elimino la conexion del cliente 1

servidor.enviar_mensaje("Hola clientes")
#envia el mensaje a enviar_mensaje para que se pueda printear esto