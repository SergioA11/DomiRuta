from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from modelo.operacion import Operacion
from modelo.pedido import Pedido
from util.recursion import (buscar_recursivo, contar_urgentes, invertir_lista, sumar_valores)


def prueba_insertar_inicio_y_final() -> None:
    """Verifica el orden y el tamaño tras insertar."""
    lista = ListaEnlazada()
    lista.insertar_inicio(10)
    lista.insertar_inicio(20)
    lista.insertar_final(5)
    assert len(lista) == 3
    assert lista._cabeza._dato == 20
    assert lista._cola._dato == 5


def prueba_buscar_y_str() -> None:
    """Verifica buscar y la representación en texto."""
    lista = ListaEnlazada()
    lista.insertar_inicio(10)
    lista.insertar_inicio(20)
    lista.insertar_final(5)
    assert str(lista) == "20 -> 10 -> 5"
    assert lista.buscar(10) == 1
    assert lista.buscar(99) == -1
    assert str(ListaEnlazada()) == "(Lista vacía)"


def prueba_obtener_e_insertar_en() -> None:
    """Verifica obtener, insertar_en y sus errores."""
    lista = ListaEnlazada()
    lista.insertar_final(1)
    lista.insertar_final(3)
    lista.insertar_en(1, 2)        # medio
    lista.insertar_en(0, 0)        # inicio
    lista.insertar_en(4, 4)        # final
    assert str(lista) == "0 -> 1 -> 2 -> 3 -> 4"
    assert len(lista) == 5
    assert lista.obtener(2) == 2
    assert lista._cola._dato == 4
    try:
        lista.obtener(5)
        assert False, "Debió lanzar IndexError"
    except IndexError:
        pass
    try:
        lista.insertar_en(9, 1)
        assert False, "Debió lanzar IndexError"
    except IndexError:
        pass


def prueba_eliminar() -> None:
    """Caso 1: eliminar de una lista vacía y los casos borde."""
    lista = ListaEnlazada()
    assert lista.eliminar(1) is False            # lista vacía
    for n in (1, 2, 3, 4):
        lista.insertar_final(n)
    assert lista.eliminar(1) is True             # cabeza
    assert str(lista) == "2 -> 3 -> 4"
    assert lista.eliminar(3) is True             # medio
    assert str(lista) == "2 -> 4"
    assert lista.eliminar(4) is True             # cola
    assert lista._cola._dato == 2
    lista.insertar_final(9)                      # la cola sigue bien
    assert str(lista) == "2 -> 9"
    assert lista.eliminar(99) is False           # no existe
    assert lista.eliminar(2) is True
    assert lista.eliminar(9) is True             # queda vacía
    assert lista.esta_vacia()
    assert lista._cabeza is None and lista._cola is None
    assert len(lista) == 0


def prueba_modelo() -> None:
    """Verifica que un cliente guarde pedidos en su historial."""
    cliente = Cliente(1, "Ana", "3001234567", "Chipre")
    cliente.agregar_pedido(Pedido(1, 1, "Pizza", 25000.0, "Chipre", False))
    cliente.agregar_pedido(Pedido(2, 1, "Sushi", 40000.0, "Palogrande", True))
    assert len(cliente._historial) == 2
    assert cliente._historial.obtener(1)._descripcion == "Sushi"


def prueba_operacion() -> None:
    """Verifica que la operación guarde sus datos."""
    pedido = Pedido(1, 1, "Pizza", 25000.0, "Chipre", False)
    op = Operacion("CANCELAR_PEDIDO", pedido, pedido._estado)
    assert op._tipo == "CANCELAR_PEDIDO"
    assert op._dato_afectado is pedido


def prueba_recursion() -> None:
    """Caso 2: invertir 1 -> 2 -> 3 -> 4, y las demás funciones recursivas."""
    cliente = Cliente(1, "Ana", "300", "Chipre")
    cliente.agregar_pedido(Pedido(1, 1, "Pizza", 25000.0, "Chipre", False))
    cliente.agregar_pedido(Pedido(2, 1, "Sushi", 40000.0, "Palogrande", True))
    cliente.agregar_pedido(Pedido(3, 1, "Pollo", 15000.0, "Chipre", True))
    cabeza = cliente._historial._cabeza
    assert sumar_valores(cabeza) == 80000.0
    assert contar_urgentes(cabeza) == 2
    assert sumar_valores(None) == 0.0

    numeros = ListaEnlazada()
    for n in (1, 2, 3, 4):
        numeros.insertar_final(n)
    assert buscar_recursivo(numeros._cabeza, 4) is True
    assert buscar_recursivo(numeros._cabeza, 9) is False

    vieja_cabeza = numeros._cabeza
    numeros._cabeza = invertir_lista(vieja_cabeza)
    numeros._cola = vieja_cabeza
    assert str(numeros) == "4 -> 3 -> 2 -> 1"
    assert numeros._cola._dato == 1


if __name__ == "__main__":
    prueba_insertar_inicio_y_final()
    prueba_buscar_y_str()
    prueba_obtener_e_insertar_en()
    prueba_eliminar()
    prueba_modelo()
    prueba_operacion()
    prueba_recursion()
    print("Todas las pruebas pasaron")