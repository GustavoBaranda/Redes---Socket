import socket
import threading
import sys
from servidor.db import guardar_mensaje

# Función para inicializar el socket del servidor TCP.
# Configura el socket, lo enlaza al host y puerto indicados y lo pone a escuchar conexiones entrantes.
def inicializar_socket(host='localhost', puerto=5000):
    try:
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((host, puerto))
        servidor.listen(5)
        print(f"Servidor escuchando en {host}:{puerto}...")
        return servidor
    except socket.error as e:
        print(f"Error al configurar el socket: {e}")
        sys.exit(1)

# Función para aceptar conexiones entrantes de clientes.
# Por cada cliente que se conecta, crea un hilo para manejar su comunicación.
def aceptar_conexiones(servidor):
    try:
        while True:
            cliente_socket, direccion = servidor.accept()
            print(f"Conexión establecida desde {direccion}")
            hilo = threading.Thread(target=manejar_cliente, args=(cliente_socket, direccion), daemon=True)
            hilo.start()
    except KeyboardInterrupt:
        print("\nServidor detenido por el usuario.")
    except Exception as e:
        print(f"Error en aceptar_conexiones: {e}")
    finally:
        servidor.close()

# Función para manejar la comunicación con un cliente conectado.
# Recibe mensajes, los guarda en la base de datos y responde al cliente con el resultado.
def manejar_cliente(cliente_socket, direccion):
    try:
        with cliente_socket:
            while True:
                try:
                    mensaje = cliente_socket.recv(1024).decode()
                    if not mensaje:
                        break
                    print(f"Mensaje recibido de {direccion}: {mensaje}")
                    timestamp = guardar_mensaje(mensaje, direccion[0])
                    if timestamp:
                        respuesta = f"Mensaje recibido: {timestamp}"
                    else:
                        respuesta = "Error al guardar el mensaje"
                    cliente_socket.sendall(respuesta.encode())
                except Exception as e:
                    print(f"Error al recibir datos de {direccion}: {e}")
                    break
    finally:
        print(f"Conexión cerrada con {direccion}")