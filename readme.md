# 🔌 Chat TCP Cliente-Servidor — PFO 1 · Redes

<p>
  <img align="left" src="https://img.shields.io/badge/Python-3.7%2B-3776AB?style=flat&logo=python&logoColor=white" alt="Python" />
  <img align="left" src="https://img.shields.io/badge/Protocol-TCP%2FSocket-FF6B35?style=flat" alt="TCP/Socket" />
  <img align="left" src="https://img.shields.io/badge/Database-SQLite3-003B57?style=flat&logo=sqlite&logoColor=white" alt="SQLite" />
  <img align="left" src="https://img.shields.io/badge/Threading-Multihilo-FF8C00?style=flat" alt="Multihilo" />
  <img align="left" src="https://img.shields.io/badge/IFTS__29-Redes_y_Sistemas_Distribuidos-2E7D32?style=flat" alt="IFTS 29" />
</p>
<br clear="all">

> **Práctica Formativa Obligatoria 1 (PFO 1) — Redes y Sistemas Distribuidos**  
> **Instituto de Formación Técnica Superior N° 29 (IFTS 29)**  
> **Autor:** BARANDA CABRERA, Gustavo Daniel

---

## 📖 Descripción del Proyecto

Sistema de **chat TCP cliente-servidor multihilo** desarrollado en Python. El servidor acepta múltiples conexiones simultáneas mediante hilos (`threading`), almacena cada mensaje recibido en una base de datos **SQLite** (`chat.db`) junto con la IP del cliente y el timestamp, y responde al cliente confirmando la recepción.

El cliente permite enviar mensajes al servidor de forma interactiva desde la consola, con reintentos automáticos de conexión.

---

## 🏗️ Arquitectura

```
┌────────────────────────────────────────┐
│           Cliente (clientes.py)        │
│  - Conecta vía TCP a localhost:5000    │
│  - Envía mensajes por consola          │
│  - Escribe 'exito' para desconectar    │
└──────────────┬─────────────────────────┘
               │ TCP Socket
┌──────────────▼─────────────────────────┐
│          Servidor (server.py)          │
│  - Escucha en localhost:5000           │
│  - Thread por cada cliente conectado   │
│                                        │
│  ┌─────────────┐  ┌─────────────────┐  │
│  │ network.py  │  │    db.py        │  │
│  │ (Sockets +  │  │ (SQLite3 +      │  │
│  │ Threading)  │  │  Persistencia)  │  │
│  └─────────────┘  └────────┬────────┘  │
└───────────────────────────┼────────────┘
                            │
               ┌────────────▼───────────┐
               │       chat.db          │
               │  Tabla: mensajes       │
               │  (id, contenido,       │
               │   fecha_envio,         │
               │   ip_cliente)          │
               └────────────────────────┘
```

---

## 🗂️ Estructura del Proyecto

```
Redes---Socket/
│
├── server.py           # Punto de entrada del servidor (args + init)
├── clientes.py         # Script del cliente TCP interactivo
├── chat.db             # Base de datos SQLite (generada automáticamente)
├── readme.md           # Instrucciones básicas de ejecución
│
└── servidor/           # Módulo del servidor
    ├── __init__.py     # Inicialización del paquete
    ├── db.py           # Conexión, creación de tabla y guardado de mensajes
    └── network.py      # Socket TCP, aceptación de conexiones y manejo de clientes
```

---

## 🛠️ Tecnologías Utilizadas

| Módulo | Descripción |
|---|---|
| `socket` | Comunicación TCP cliente-servidor |
| `threading` | Hilos daemon por cliente (multihilo) |
| `sqlite3` | Persistencia de mensajes en `chat.db` |
| `argparse` | Argumentos de línea de comandos (`--host`, `--puerto`) |
| `datetime` | Timestamp de recepción de mensajes |

---

## ⚙️ Módulos del Servidor

| Archivo | Función |
|---|---|
| `server.py` | Entry point: inicializa DB, socket y acepta conexiones |
| `servidor/db.py` | `inicializar_db()` → crea tabla `mensajes`; `guardar_mensaje()` → inserta en SQLite |
| `servidor/network.py` | `inicializar_socket()` → bind/listen; `aceptar_conexiones()` → loop + threads; `manejar_cliente()` → recv/send |
| `clientes.py` | `conectar_al_servidor()` → 3 reintentos; `enviar_mensajes()` → loop hasta `'exito'` |

---

## 🗄️ Esquema de Base de Datos

```sql
CREATE TABLE IF NOT EXISTS mensajes (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    contenido   TEXT    NOT NULL,
    fecha_envio TEXT    NOT NULL,
    ip_cliente  TEXT    NOT NULL
);
```

---

## 🚀 Instalación y Uso

### Requisitos
- Python 3.7 o superior
- Sin dependencias externas (solo librería estándar de Python)

### 1. Clonar el repositorio

```bash
git clone https://github.com/GustavoBaranda/Redes---Socket.git
cd Redes---Socket
```

### 2. Iniciar el Servidor

```bash
# Puerto por defecto: 5000
python server.py

# Puerto personalizado
python server.py --host localhost --puerto 5001
```

### 3. Conectar un Cliente

```bash
# En otra terminal
python clientes.py

# Con parámetros personalizados
python clientes.py --host localhost --puerto 5001
```

> Escribí mensajes en la consola del cliente y presioná Enter para enviarlos.  
> Escribí **`exito`** para cerrar la conexión.

---

## 🎓 Contexto Académico

| | |
|---|---|
| **Institución** | IFTS N° 29 (Instituto de Formación Técnica Superior N° 29) |
| **Carrera** | Tecnicatura Superior en Desarrollo de Software |
| **Materia** | Redes y Sistemas Distribuidos |
| **Trabajo** | PFO 1 — Práctica Formativa Obligatoria 1 |
| **Autor** | Gustavo Baranda |

---

## 👤 Autor

**Gustavo Baranda**

[![GitHub](https://img.shields.io/badge/GitHub-GustavoBaranda-181717?style=flat&logo=github)](https://github.com/GustavoBaranda)

---

<div align="center">
  PFO 1 · <strong>Redes y Sistemas Distribuidos</strong> · IFTS N° 29
</div>
