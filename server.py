from servidor.db import inicializar_db
from servidor.network import inicializar_socket, aceptar_conexiones

# Punto de entrada del servidor: procesa argumentos de host y puerto,
# inicializa la base de datos, crea el socket y comienza a aceptar conexiones de clientes.
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Servidor de chat TCP con SQLite.")
    parser.add_argument('--host', default='localhost', help='Host para escuchar (default: localhost)')
    parser.add_argument('--puerto', type=int, default=5000, help='Puerto para escuchar (default: 5000)')
    args = parser.parse_args()

    inicializar_db()
    servidor = inicializar_socket(args.host, args.puerto)
    aceptar_conexiones(servidor)