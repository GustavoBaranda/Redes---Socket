import sqlite3
from datetime import datetime
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'chat.db')

# Función para inicializar la base de datos SQLite.
# Crea la tabla 'mensajes' si no existe, con campos para el contenido, fecha de envío e IP del cliente.
def inicializar_db():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS mensajes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contenido TEXT NOT NULL,
                fecha_envio TEXT NOT NULL,
                ip_cliente TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()
    except sqlite3.Error as e:
        print(f"Error al inicializar la base de datos: {e}")
        exit(1)

# Función para guardar un mensaje en la base de datos.
# Recibe el contenido del mensaje y la IP del cliente, almacena ambos junto con la fecha y hora actual.
# Devuelve el timestamp del mensaje guardado o None si ocurre un error.
def guardar_mensaje(contenido, ip_cliente):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute('''
            INSERT INTO mensajes (contenido, fecha_envio, ip_cliente)
            VALUES (?, ?, ?)
        ''', (contenido, timestamp, ip_cliente))
        conn.commit()
        conn.close()
        return timestamp
    except sqlite3.Error as e:
        print(f"Error al guardar el mensaje: {e}")
        return