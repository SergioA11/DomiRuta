from estructuras.cola import Cola
from estructuras.arbol_bst import ArbolBST
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.pila import Pila
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente
from modelo.operacion import Operacion
from modelo.pedido import EstadoPedido, Pedido
from servicios.directorio_clientes import DirectorioClientes
from servicios.gestor_pedidos import GestorPedidos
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


def prueba_pila() -> None:
    """Verifica el orden LIFO y el error al desapilar una pila vacía."""
    pila = Pila()
    assert pila.esta_vacia()
    pila.apilar(1)
    pila.apilar(2)
    pila.apilar(3)
    assert len(pila) == 3
    assert pila.cima() == 3
    assert pila.desapilar() == 3
    assert pila.desapilar() == 2
    assert pila.desapilar() == 1
    assert pila.esta_vacia()
    try:
        pila.desapilar()
        assert False, "Debió lanzar IndexError"
    except IndexError:
        pass


def prueba_cola() -> None:
    """Verifica el orden FIFO y los casos borde."""
    cola = Cola()
    assert cola.esta_vacia()
    cola.encolar(1)
    cola.encolar(2)
    cola.encolar(3)
    assert len(cola) == 3
    assert cola.frente() == 1
    assert cola.desencolar() == 1
    assert cola.desencolar() == 2
    assert cola.desencolar() == 3
    assert cola.esta_vacia()
    cola.encolar(7)                  # la cola sigue sirviendo tras vaciarse
    assert cola.frente() == 7
    cola.desencolar()
    try:
        cola.desencolar()
        assert False, "Debió lanzar IndexError"
    except IndexError:
        pass


def prueba_cola_prioridad() -> None:
    """Caso 4: A normal, B urgente, C normal, D urgente: sale B, D, A, C."""
    cola = ColaPrioridad()
    cola.encolar("A")
    cola.encolar("B", True)
    cola.encolar("C")
    cola.encolar("D", True)
    assert len(cola) == 4
    assert cola.desencolar() == "B"
    assert cola.desencolar() == "D"
    assert cola.desencolar() == "A"
    assert cola.desencolar() == "C"
    assert cola.esta_vacia()


def prueba_gestor_pedidos() -> None:
    """Verifica crear, asignar por prioridad y cancelar."""
    gestor = GestorPedidos()
    cliente = Cliente(1, "Ana", "300", "Chipre")
    p1 = gestor.crear_pedido(cliente, "Pizza", 25000.0, "Chipre", False)
    p2 = gestor.crear_pedido(cliente, "Sushi", 40000.0, "Palogrande", True)
    p3 = gestor.crear_pedido(cliente, "Pollo", 15000.0, "Chipre", False)
    assert len(cliente._historial) == 3
    assert gestor.asignar_siguiente() is p2            # el urgente primero
    assert p2._estado == EstadoPedido.ASIGNADO
    assert gestor.cancelar_pedido(p1._id) is True
    assert p1._estado == EstadoPedido.CANCELADO
    assert gestor.asignar_siguiente() is p3            # salta el cancelado
    assert gestor.asignar_siguiente() is None          # ya no hay más
    assert gestor.cancelar_pedido(999) is False        # no existe


def prueba_cola_eliminar() -> None:
    """Verifica que eliminar quite el dato sin alterar el orden."""
    cola = Cola()
    cola.encolar(1)
    cola.encolar(2)
    cola.encolar(3)
    assert cola.eliminar(2) is True
    assert cola.eliminar(9) is False
    assert len(cola) == 2
    assert cola.desencolar() == 1
    assert cola.desencolar() == 3


def prueba_deshacer() -> None:
    """Caso 3: crear, cancelar y deshacer: el pedido vuelve a EN_ESPERA."""
    gestor = GestorPedidos()
    cliente = Cliente(1, "Ana", "300", "Chipre")
    pedido = gestor.crear_pedido(cliente, "Pizza", 25000.0, "Chipre", False)
    assert gestor.cancelar_pedido(pedido._id) is True
    assert pedido._estado == EstadoPedido.CANCELADO
    assert gestor.deshacer()._tipo == "CANCELAR_PEDIDO"
    assert pedido._estado == EstadoPedido.EN_ESPERA
    assert gestor.asignar_siguiente() is pedido        # volvió a la cola
    assert gestor.deshacer()._tipo == "ASIGNAR_PEDIDO"
    assert pedido._estado == EstadoPedido.EN_ESPERA
    assert gestor.deshacer()._tipo == "CREAR_PEDIDO"
    assert pedido._estado == EstadoPedido.CANCELADO
    assert gestor.asignar_siguiente() is None
    assert gestor.deshacer() is None                   # pila vacía


def prueba_tabla_hash_colisiones() -> None:
    """Caso 5: las claves 3, 14 y 25 (capacidad 11) caen en la posición 3."""
    tabla = TablaHash()
    tabla.insertar(3, "a")
    tabla.insertar(14, "b")
    tabla.insertar(25, "c")
    assert tabla._indice(3) == 3 and tabla._indice(14) == 3 and tabla._indice(25) == 3
    assert len(tabla._tabla[3]) == 3
    assert tabla.buscar(3) == "a" and tabla.buscar(14) == "b" and tabla.buscar(25) == "c"
    assert tabla.buscar(99) is None


def prueba_tabla_hash_redimensiona() -> None:
    """Caso 6: con 12 elementos se redimensiona y se conservan los datos."""
    tabla = TablaHash()
    for n in range(12):
        tabla.insertar(n, n * 10)
    assert tabla._capacidad == 23, tabla._capacidad
    assert len(tabla) == 12
    for n in range(12):
        assert tabla.buscar(n) == n * 10
    assert tabla.eliminar(5) is True
    assert tabla.eliminar(5) is False
    assert tabla.buscar(5) is None
    assert len(tabla) == 11
    tabla.insertar(0, 999)
    assert tabla.buscar(0) == 999 and len(tabla) == 11
    assert str(TablaHash()) == "(Tabla vacía)"


def prueba_arbol_basico() -> None:
    """Verifica insertar, buscar, mínimo y máximo."""
    arbol = ArbolBST()
    assert arbol.esta_vacio()
    assert len(arbol) == 0
    assert arbol.buscar(5) is None
    try:
        arbol.minimo()
        assert False, "Debió lanzar IndexError"
    except IndexError:
        pass
    try:
        arbol.maximo()
        assert False, "Debió lanzar IndexError"
    except IndexError:
        pass
    assert arbol.insertar(50) is True
    arbol.insertar(30)
    arbol.insertar(70)
    arbol.insertar(20)
    arbol.insertar(40)
    arbol.insertar(60)
    arbol.insertar(80)
    assert len(arbol) == 7
    assert not arbol.esta_vacio()
    assert arbol.insertar(50) is False
    assert arbol.insertar(20) is False
    assert len(arbol) == 7
    assert arbol.minimo() == 20
    assert arbol.maximo() == 80
    assert arbol.buscar(60) == 60
    assert arbol.buscar(20) == 20
    assert arbol.buscar(99) is None
    assert arbol._raiz._dato == 50
    assert arbol._raiz._izquierdo._dato == 30
    assert arbol._raiz._derecho._dato == 70


def prueba_arbol_un_nodo_y_texto() -> None:
    """Verifica un árbol de un solo nodo y que funcione con textos."""
    arbol = ArbolBST()
    arbol.insertar("m")
    assert arbol.minimo() == "m" and arbol.maximo() == "m"
    arbol.insertar("c")
    arbol.insertar("x")
    assert arbol.minimo() == "c"
    assert arbol.maximo() == "x"
    assert arbol.buscar("x") == "x"


def crear_arbol() -> ArbolBST:
    """Crea el árbol de ejemplo 50, 30, 70, 20, 40, 60, 80."""
    arbol = ArbolBST()
    for n in (50, 30, 70, 20, 40, 60, 80):
        arbol.insertar(n)
    return arbol


def prueba_arbol_altura_y_conteos() -> None:
    """Verifica altura, contar_nodos y contar_hojas."""
    vacio = ArbolBST()
    assert vacio.altura() == 0 and vacio.contar_nodos() == 0 and vacio.contar_hojas() == 0
    uno = ArbolBST()
    uno.insertar(5)
    assert uno.altura() == 1 and uno.contar_nodos() == 1 and uno.contar_hojas() == 1
    arbol = crear_arbol()
    assert arbol.altura() == 3 and arbol.contar_nodos() == 7 and arbol.contar_hojas() == 4
    cadena = ArbolBST()
    for n in range(1, 6):
        cadena.insertar(n)
    assert cadena.altura() == 5 and cadena.contar_nodos() == 5 and cadena.contar_hojas() == 1


def prueba_arbol_eliminar() -> None:
    """Verifica eliminar: hoja, un hijo, dos hijos y vaciar el árbol."""
    arbol = ArbolBST()
    assert arbol.eliminar(1) is False
    arbol = crear_arbol()
    assert arbol.eliminar(99) is False and len(arbol) == 7
    assert arbol.eliminar(20) is True            # hoja
    assert arbol._raiz._izquierdo._izquierdo is None
    assert len(arbol) == 6 and arbol.buscar(20) is None
    assert arbol.eliminar(30) is True            # un hijo (queda 40)
    assert arbol._raiz._izquierdo._dato == 40
    assert len(arbol) == 5
    arbol = crear_arbol()
    assert arbol.eliminar(50) is True            # dos hijos (la raíz)
    assert arbol._raiz._dato == 60
    assert arbol._raiz._derecho._dato == 70
    assert arbol._raiz._derecho._izquierdo is None
    assert arbol._raiz._izquierdo._dato == 30
    assert len(arbol) == 6 and arbol.buscar(50) is None
    assert arbol.contar_nodos() == 6 and arbol.minimo() == 20 and arbol.maximo() == 80
    assert arbol.eliminar(70) is True            # dos hijos, sucesor 80
    assert arbol.buscar(80) == 80 and arbol.buscar(70) is None
    for n in (60, 30, 20, 40, 80):               # vaciar todo
        assert arbol.eliminar(n) is True
    assert arbol.esta_vacio() and len(arbol) == 0 and arbol._raiz is None
    assert arbol.altura() == 0


def prueba_recorridos_arbol() -> None:
    """Caso 7 del enunciado y los otros tres recorridos."""
    arbol = ArbolBST()
    assert str(arbol.inorden()) == "(Lista vacía)"
    assert str(arbol.por_niveles()) == "(Lista vacía)"
    for n in (50, 30, 70, 20, 40, 60, 80):
        arbol.insertar(n)
    assert str(arbol.inorden()) == "20 -> 30 -> 40 -> 50 -> 60 -> 70 -> 80"
    assert str(arbol.preorden()) == "50 -> 30 -> 20 -> 40 -> 70 -> 60 -> 80"
    assert str(arbol.postorden()) == "20 -> 40 -> 30 -> 60 -> 80 -> 70 -> 50"
    assert str(arbol.por_niveles()) == "50 -> 30 -> 70 -> 20 -> 40 -> 60 -> 80"
    assert len(arbol.inorden()) == 7


def prueba_arbol_eliminar_raiz_inorden() -> None:
    """Caso 8: eliminar la raíz 50 y recorrer en inorden."""
    arbol = ArbolBST()
    for n in (50, 30, 70, 20, 40, 60, 80):
        arbol.insertar(n)
    assert arbol.eliminar(50) is True
    assert str(arbol.inorden()) == "20 -> 30 -> 40 -> 60 -> 70 -> 80"
    assert str(arbol.por_niveles()) == "60 -> 30 -> 70 -> 20 -> 40 -> 80"


def codigos_de(lista: ListaEnlazada[Cliente]) -> str:
    """Retorna los códigos de una lista de clientes como texto: '200,300'."""
    texto = ""
    actual = lista._cabeza
    while actual is not None:
        texto += ("," if texto else "") + str(actual._dato._codigo)
        actual = actual._siguiente
    return texto


def prueba_directorio_clientes() -> None:
    """Registro, búsqueda y reportes ordenado y por rango."""
    directorio = DirectorioClientes()
    assert len(directorio) == 0
    assert codigos_de(directorio.reporte_ordenado()) == ""
    assert codigos_de(directorio.reporte_rango(1, 999)) == ""
    for codigo in (500, 300, 700, 200, 400, 600, 800):
        assert directorio.registrar(Cliente(codigo, "N" + str(codigo), "300", "Centro")) is True
    assert directorio.registrar(Cliente(300, "Repetido", "1", "x")) is False
    assert len(directorio) == 7
    assert directorio.buscar(600)._nombre == "N600"
    assert directorio.buscar(999) is None
    assert codigos_de(directorio.reporte_ordenado()) == "200,300,400,500,600,700,800"
    assert codigos_de(directorio.reporte_rango(300, 600)) == "300,400,500,600"
    assert codigos_de(directorio.reporte_rango(350, 650)) == "400,500,600"
    assert codigos_de(directorio.reporte_rango(500, 500)) == "500"
    assert codigos_de(directorio.reporte_rango(0, 100)) == ""
    assert codigos_de(directorio.reporte_rango(900, 999)) == ""
    assert codigos_de(directorio.reporte_rango(600, 300)) == ""
    assert Cliente(1, "a", "b", "c") < Cliente(2, "a", "b", "c")
    assert Cliente(1, "a", "b", "c") == Cliente(1, "z", "z", "z")


if __name__ == "__main__":
    prueba_insertar_inicio_y_final()
    prueba_buscar_y_str()
    prueba_obtener_e_insertar_en()
    prueba_eliminar()
    prueba_modelo()
    prueba_operacion()
    prueba_recursion()
    prueba_pila()
    prueba_cola()
    prueba_cola_prioridad()
    prueba_gestor_pedidos()
    prueba_cola_eliminar()
    prueba_deshacer()
    prueba_tabla_hash_colisiones()
    prueba_tabla_hash_redimensiona()
    prueba_arbol_basico()
    prueba_arbol_un_nodo_y_texto()
    prueba_arbol_altura_y_conteos()
    prueba_arbol_eliminar()
    prueba_recorridos_arbol()
    prueba_arbol_eliminar_raiz_inorden()
    prueba_directorio_clientes()
    print("Todas las pruebas pasaron")