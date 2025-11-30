import sqlite3

DB = "zara.db"

def obtener_conexion():
    return sqlite3.connect(DB)

def listar_almacenes():
    con = obtener_conexion()
    cur = con.cursor()
    cur.execute("SELECT nombre FROM almacenes")
    datos = [fila[0] for fila in cur.fetchall()]
    con.close()
    return datos

def listar_tiendas():
    con = obtener_conexion()
    cur = con.cursor()
    cur.execute("SELECT nombre FROM tiendas")
    datos = [fila[0] for fila in cur.fetchall()]
    con.close()
    return datos

def obtener_rutas():
    con = obtener_conexion()
    cur = con.cursor()
    cur.execute("SELECT origen, destino, distancia FROM rutas")
    datos = cur.fetchall()
    con.close()
    return datos
