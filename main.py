"""Menú principal de DomiRuta (Fase 1)."""
from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from modelo.pedido import Pedido
from util.recursion import contar_urgentes, sumar_valores


def leer_entero(mensaje: str) -> int:
    """Pide un entero y repite hasta que el usuario escriba uno válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe escribir un número entero.")


def buscar_cliente(clientes: ListaEnlazada[Cliente], codigo: int):
    """Retorna el cliente con ese código o None si no existe."""
    actual = clientes._cabeza
    while actual is not None:
        if actual._dato._codigo == codigo:
            return actual._dato
        actual = actual._siguiente
    return None


def registrar_cliente(clientes: ListaEnlazada[Cliente]) -> None:
    """Registra un cliente nuevo si el código no está repetido."""
    codigo = leer_entero("Código: ")
    if buscar_cliente(clientes, codigo) is not None:
        print("Ya existe un cliente con ese código.")
        return
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    barrio = input("Barrio: ")
    clientes.insertar_final(Cliente(codigo, nombre, telefono, barrio))
    print("Cliente registrado.")


def crear_pedido(clientes: ListaEnlazada[Cliente], id_pedido: int) -> bool:
    """Crea un pedido y lo agrega al historial del cliente; retorna si lo creó."""
    codigo = leer_entero("Código del cliente: ")
    cliente = buscar_cliente(clientes, codigo)
    if cliente is None:
        print("Cliente no encontrado.")
        return False
    descripcion = input("Descripción: ")
    valor = float(leer_entero("Valor: "))
    barrio = input("Barrio de destino: ")
    urgente = input("¿Urgente? (s/n): ").lower() == "s"
    cliente.agregar_pedido(
        Pedido(id_pedido, codigo, descripcion, valor, barrio, urgente))
    print(f"Pedido {id_pedido} creado.")
    return True


def mostrar_historial(clientes: ListaEnlazada[Cliente]) -> None:
    """Muestra el historial de un cliente y el total recursivo de sus pedidos."""
    codigo = leer_entero("Código del cliente: ")
    cliente = buscar_cliente(clientes, codigo)
    if cliente is None:
        print("Cliente no encontrado.")
        return
    print(cliente)
    print(cliente._historial)
    cabeza = cliente._historial._cabeza
    print(f"Total de pedidos: ${sumar_valores(cabeza)}")
    print(f"Pedidos urgentes: {contar_urgentes(cabeza)}")


def main() -> None:
    """Ejecuta el menú principal."""
    clientes: ListaEnlazada[Cliente] = ListaEnlazada()
    id_pedido = 1
    opcion = -1
    while opcion != 0:
        print("\n=== DomiRuta ===")
        print("1. Registrar cliente")
        print("2. Crear pedido")
        print("3. Ver historial y total de un cliente")
        print("0. Salir")
        opcion = leer_entero("Opción: ")
        if opcion == 1:
            registrar_cliente(clientes)
        elif opcion == 2:
            if crear_pedido(clientes, id_pedido):
                id_pedido += 1
        elif opcion == 3:
            mostrar_historial(clientes)
        elif opcion != 0:
            print("Opción inválida.")


if __name__ == "__main__":
    main()