import heapq
from modelos import obtener_rutas
# ========================================================
# Crear el grafo en memoria
# ========================================================
def crear_grafo():
    rutas = obtener_rutas()
    grafo = {}

    for origen, destino, d in rutas:
        grafo.setdefault(origen, []).append((destino, d))
    return grafo
# ========================================================
# DIJKSTRA
# ========================================================
def dijkstra(inicio, fin):
    grafo = crear_grafo()

    cola = [(0, inicio, [])]
    visitados = set()

    while cola:
        dist, actual, camino = heapq.heappop(cola)

        if actual in visitados:
            continue
        visitados.add(actual)

        camino = camino + [actual]

        if actual == fin:
            return dist, camino

        for vecino, peso in grafo.get(actual, []):
            if vecino not in visitados:
                heapq.heappush(cola, (dist + peso, vecino, camino))

    return None, None
