"""Menú principal de DomiRuta."""
from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from servicios.gestor_pedidos import GestorPedidos
from util.recursion import contar_urgentes, sumar_valores
from estructuras.tabla_hash import TablaHash

def leer_entero(mensaje: str) -> int:
    """Pide un entero y repite hasta que el usuario escriba uno válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe escribir un número entero.")


def buscar_cliente(clientes: TablaHash[Cliente], codigo: int):
    """Retorna el cliente con ese código o None si no existe."""
    return clientes.buscar(codigo)


def registrar_cliente(clientes: TablaHash[Cliente]) -> None:
    """Registra un cliente nuevo si el código no está repetido."""
    codigo = leer_entero("Código: ")
    if buscar_cliente(clientes, codigo) is not None:
        print("Ya existe un cliente con ese código.")
        return
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    barrio = input("Barrio: ")
    clientes.insertar(codigo, Cliente(codigo, nombre, telefono, barrio))
    print("Cliente registrado.")


def mostrar_cliente(clientes: TablaHash[Cliente]) -> None:
    """Busca un cliente por código y lo muestra."""
    cliente = buscar_cliente(clientes, leer_entero("Código: "))
    if cliente is None:
        print("Cliente no encontrado.")
    else:
        print(cliente)


def crear_pedido(clientes: TablaHash[Cliente], gestor: GestorPedidos) -> None:
    """Crea un pedido para un cliente y lo pone en la cola de espera."""
    cliente = buscar_cliente(clientes, leer_entero("Código del cliente: "))
    if cliente is None:
        print("Cliente no encontrado.")
        return
    descripcion = input("Descripción: ")
    valor = float(leer_entero("Valor: "))
    barrio = input("Barrio de destino: ")
    urgente = input("¿Urgente? (s/n): ").lower() == "s"
    pedido = gestor.crear_pedido(cliente, descripcion, valor, barrio, urgente)
    print(f"Pedido creado: {pedido}")


def asignar_siguiente(gestor: GestorPedidos) -> None:
    """Asigna el siguiente pedido de la cola de espera."""
    pedido = gestor.asignar_siguiente()
    if pedido is None:
        print("No hay pedidos en espera.")
    else:
        print(f"Pedido asignado: {pedido}")


def cancelar_pedido(gestor: GestorPedidos) -> None:
    """Cancela un pedido por su id."""
    if gestor.cancelar_pedido(leer_entero("Id del pedido: ")):
        print("Pedido cancelado.")
    else:
        print("No se pudo cancelar (no existe o ya no está en espera).")


def mostrar_historial(clientes: TablaHash[Cliente]) -> None:
    """Muestra el historial de un cliente y el total recursivo de sus pedidos."""
    cliente = buscar_cliente(clientes, leer_entero("Código del cliente: "))
    if cliente is None:
        print("Cliente no encontrado.")
        return
    print(cliente)
    print(cliente._historial)
    cabeza = cliente._historial._cabeza
    print(f"Total de pedidos: ${sumar_valores(cabeza)}")
    print(f"Pedidos urgentes: {contar_urgentes(cabeza)}")

def deshacer(gestor: GestorPedidos) -> None:
    """Revierte la última operación del gestor."""
    operacion = gestor.deshacer()
    if operacion is None:
        print("No hay operaciones para deshacer.")
    else:
        print(f"Se deshizo: {operacion}")

def main() -> None:
    """Ejecuta el menú principal."""
    clientes: TablaHash[Cliente] = TablaHash()
    gestor = GestorPedidos()
    opcion = -1
    while opcion != 0:
        print("\n=== DomiRuta ===")
        print("1. Registrar cliente")
        print("2. Buscar cliente por código")
        print("3. Crear pedido")
        print("4. Asignar siguiente pedido")
        print("5. Cancelar pedido")
        print("6. Ver cola de espera")
        print("7. Ver historial y total de un cliente")
        print("8. Deshacer última operación")
        print("0. Salir")
        opcion = leer_entero("Opción: ")
        if opcion == 1:
            registrar_cliente(clientes)
        elif opcion == 2:
            mostrar_cliente(clientes)
        elif opcion == 3:
            crear_pedido(clientes, gestor)
        elif opcion == 4:
            asignar_siguiente(gestor)
        elif opcion == 5:
            cancelar_pedido(gestor)
        elif opcion == 6:
            print(gestor.ver_cola())
        elif opcion == 7:
            mostrar_historial(clientes)
        elif opcion == 8:
            deshacer(gestor)
        elif opcion != 0:
            print("Opción inválida.")


if __name__ == "__main__":
    main()