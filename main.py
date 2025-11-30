from modelos import listar_almacenes, listar_tiendas
from logica_envios import dijkstra
from simulador_pedidos import simular_pedido

def mostrar_menu():
    print("\n=== ZARA LOGISTICS MADRID ===")
    print("1. Ver almacenes")
    print("2. Ver tiendas")
    print("3. Calcular ruta entre dos puntos")
    print("4. Simular pedido online")
    print("5. Salir")

def elegir(lista, texto):
    print(f"\nSelecciona {texto}:")
    for i, nombre in enumerate(lista):
        print(f"{i+1}. {nombre}")
    print()

    while True:
        try:
            op = int(input("Opción: "))
            if 1 <= op <= len(lista):
                return lista[op-1]
            else:
                print("Número fuera de rango.")
        except:
            print("Introduce un número válido.")

while True:
    mostrar_menu()
    op = input("Opción: ")

    if op == "1":
        print("\nAlmacenes:")
        for a in listar_almacenes():
            print(" -", a)

    elif op == "2":
        print("\nTiendas:")
        for t in listar_tiendas():
            print(" -", t)

    elif op == "3":
        todos = listar_almacenes() + listar_tiendas()
        origen = elegir(todos, "origen")
        destino = elegir(todos, "destino")

        dist, ruta = dijkstra(origen, destino)

        if ruta:
            print("\nRuta encontrada:", " → ".join(ruta))
            print("Distancia total:", dist, "km")
        else:
            print("No existe ruta registrada.")

    elif op == "4":
        tiendas = listar_tiendas()
        destino_cliente = elegir(tiendas, "tienda destino del cliente")

        resultado = simular_pedido(destino_cliente)

        if resultado:
            print("\n====== RESULTADO DEL PEDIDO ======")
            print(f"Origen elegido: {resultado['origen']} ({resultado['tipo_origen']})")
            print("Ruta recomendada:", " → ".join(resultado["ruta"]))
            print(f"Distancia total: {resultado['distancia']} km")
        else:
            print("No existe ruta posible.")

    elif op == "5":
        break

    else:
        print("Opción inválida.")
