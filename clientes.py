import socket
import sys
import argparse

# Función para conectar al cliente con el servidor TCP.
# Realiza varios intentos de conexión antes de Salir.
def conectar_al_servidor(host, puerto, reintentos=3):
    for intento in range(1, reintentos + 1):
        try:
            cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            cliente.connect((host, puerto))
            print(f"Conectado a {host}:{puerto}")
            return cliente
        except socket.error as e:
            print(f"Intento {intento}: No se pudo conectar al servidor: {e}")
            if intento < reintentos:
                print("Reintentando...")
            else:
                print("No se pudo establecer conexión tras varios intentos.")
                sys.exit(1)

# Función para enviar mensajes al servidor y recibir respuestas.
# Permite al usuario escribir mensajes hasta que escriba 'exito' para salir.
def enviar_mensajes(cliente):
    print("Escribí mensajes para enviar al servidor. Escribí 'exito' para salir.")
    try:
        while True:
            mensaje = input("Mensaje: ").strip()
            if not mensaje:
                print("No se puede enviar un mensaje vacío.")
                continue
            if mensaje.lower() == 'exito':
                print("Cerrando conexión...")
                break
            try:
                cliente.sendall(mensaje.encode('utf-8'))
                respuesta = cliente.recv(1024).decode('utf-8')
                print("Respuesta del servidor:", respuesta)
            except Exception as e:
                print(f"Error al enviar/recibir mensaje: {e}")
                break
    finally:
        cliente.close()
        print("Conexión cerrada.")

# Punto de entrada principal del cliente.
# Procesa los argumentos de línea de comandos y ejecuta la conexión y el envío de mensajes.
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Cliente de chat TCP.")
    parser.add_argument('--host', default='localhost', help='Host del servidor (default: localhost)')
    parser.add_argument('--puerto', type=int, default=5000, help='Puerto del servidor (default: 5000)')
    args = parser.parse_args()

    cliente = conectar_al_servidor(args.host, args.puerto)
    enviar_mensajes(cliente)