from modelos import listar_almacenes, listar_tiendas
from logica_envios import dijkstra

def simular_pedido(destino_cliente):
    almacenes = listar_almacenes()
    tiendas = listar_tiendas()

    mejor_dist = float("inf")
    mejor_ruta = None
    mejor_origen = None
    tipo_origen = None

    # Probar tiendas
    for t in tiendas:
        dist, ruta = dijkstra(t, destino_cliente)
        if ruta and dist < mejor_dist:
            mejor_dist = dist
            mejor_ruta = ruta
            mejor_origen = t
            tipo_origen = "tienda"

    # Probar almacenes
    for a in almacenes:
        dist, ruta = dijkstra(a, destino_cliente)
        if ruta and dist < mejor_dist:
            mejor_dist = dist
            mejor_ruta = ruta
            mejor_origen = a
            tipo_origen = "almacén"

    if not mejor_ruta:
        return None

    return {
        "origen": mejor_origen,
        "tipo_origen": tipo_origen,
        "distancia": mejor_dist,
        "ruta": mejor_ruta
    }
