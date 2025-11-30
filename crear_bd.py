import sqlite3

conexion = sqlite3.connect("zara.db")
cursor = conexion.cursor()

# ======================
# Crear tablas
# ======================
cursor.execute("""
CREATE TABLE IF NOT EXISTS almacenes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    direccion TEXT
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS tiendas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    direccion TEXT
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS rutas(
    origen TEXT,
    destino TEXT,
    distancia REAL
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS envios(
    id_envio INTEGER PRIMARY KEY AUTOINCREMENT,
    origen TEXT,
    destino TEXT
);
""")


# ======================
# Almacenes reales (NOMBRES UNIFICADOS)
# ======================
almacenes = [
    ("CTO Castillejo", "Calle del Castillejo 4, Madrid"),
    ("Meco", "Calle Encinas 15, Meco, Madrid"),
    ("Valdemoro", "Pol. La Postura, Valdemoro, Madrid")
]

cursor.executemany("INSERT INTO almacenes(nombre, direccion) VALUES (?,?)", almacenes)


# ======================
# Tiendas Zara en Madrid (NOMBRES UNIFICADOS)
# ======================
tiendas = [
    ("Plaza España", "Plaza España 5, Madrid"),
    ("Alcobendas", "C.C. La Moraleja Green, Alcobendas"),
    ("Hermosilla", "Calle Hermosilla 15, Madrid"),
    ("Serrano", "Calle Serrano 23, Madrid")
]

cursor.executemany("INSERT INTO tiendas(nombre, direccion) VALUES (?,?)", tiendas)


# ======================================================
# Rutas realistas simplificadas
# ======================================================
rutas = [
    ("CTO Castillejo", "Plaza España", 6),
    ("CTO Castillejo", "Hermosilla", 4),
    ("CTO Castillejo", "Serrano", 5),
    ("CTO Castillejo", "Alcobendas", 17),

    ("Meco", "Alcobendas", 23),
    ("Meco", "Plaza España", 35),
    ("Meco", "Hermosilla", 33),
    ("Meco", "Serrano", 32),

    ("Valdemoro", "Plaza España", 27),
    ("Valdemoro", "Hermosilla", 29),
    ("Valdemoro", "Serrano", 30),
    ("Valdemoro", "Alcobendas", 38)
]

cursor.executemany("INSERT INTO rutas(origen, destino, distancia) VALUES (?,?,?)", rutas)

conexion.commit()
conexion.close()

print("Base de datos creada con éxito.")
