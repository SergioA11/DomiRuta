"""Experimento: búsqueda lineal en ListaEnlazada frente a TablaHash."""
import random
import time

from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente

TOTAL_CLIENTES = 10000
CADA_CUANTOS = 10          # se busca 1 de cada 10 clientes: 1000 búsquedas
CODIGO_MAXIMO = 1000000
SEMILLA = 42


def buscar_en_lista(clientes: ListaEnlazada[Cliente], codigo: int):
    """Busca un cliente por código recorriendo la lista nodo por nodo."""
    actual = clientes._cabeza
    while actual is not None:
        if actual._dato._codigo == codigo:
            return actual._dato
        actual = actual._siguiente
    return None


def main() -> None:
    """Carga los clientes y mide 1000 búsquedas en cada estructura."""
    random.seed(SEMILLA)
    lista: ListaEnlazada[Cliente] = ListaEnlazada()
    tabla: TablaHash[Cliente] = TablaHash()
    objetivos: ListaEnlazada[int] = ListaEnlazada()
    while len(tabla) < TOTAL_CLIENTES:
        codigo = random.randint(1, CODIGO_MAXIMO)
        if tabla.buscar(codigo) is None:
            cliente = Cliente(codigo, f"Cliente {codigo}", "300", "Centro")
            lista.insertar_final(cliente)
            tabla.insertar(codigo, cliente)
            # Los objetivos quedan repartidos en toda la lista.
            if len(tabla) % CADA_CUANTOS == 0:
                objetivos.insertar_final(codigo)

    inicio = time.perf_counter()
    actual = objetivos._cabeza
    while actual is not None:
        buscar_en_lista(lista, actual._dato)
        actual = actual._siguiente
    tiempo_lista = time.perf_counter() - inicio

    inicio = time.perf_counter()
    actual = objetivos._cabeza
    while actual is not None:
        tabla.buscar(actual._dato)
        actual = actual._siguiente
    tiempo_tabla = time.perf_counter() - inicio

    print(f"Clientes cargados: {len(lista)}")
    print(f"Búsquedas realizadas: {len(objetivos)}")
    print(f"Capacidad final de la tabla: {tabla._capacidad}")
    print(f"Factor de carga final: {tabla.factor_carga():.3f}")
    print(f"Tiempo en ListaEnlazada: {tiempo_lista:.6f} s")
    print(f"Tiempo en TablaHash:     {tiempo_tabla:.6f} s")
    print(f"La tabla hash fue {tiempo_lista / tiempo_tabla:.0f} veces más rápida")


if __name__ == "__main__":
    main()