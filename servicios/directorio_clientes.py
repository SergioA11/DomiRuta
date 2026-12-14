"""Directorio de clientes ordenado por código, basado en un árbol BST."""
from estructuras.arbol_bst import ArbolBST
from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente


class DirectorioClientes:
    """Guarda los clientes en un ArbolBST ordenado por código."""

    def __init__(self) -> None:
        """Crea un directorio vacío."""
        self._arbol: ArbolBST[Cliente] = ArbolBST()

    def __len__(self) -> int:
        """Retorna la cantidad de clientes registrados."""
        return len(self._arbol)

    def registrar(self, cliente: Cliente) -> bool:
        """Inserta el cliente. Retorna False si el código ya existe."""
        return self._arbol.insertar(cliente)

    def buscar(self, codigo: int) -> Cliente | None:
        """Busca un cliente por código; retorna None si no existe."""
        return self._arbol.buscar(Cliente(codigo, "", "", ""))

    def reporte_ordenado(self) -> ListaEnlazada[Cliente]:
        """Retorna todos los clientes ordenados por código (recorrido inorden)."""
        return self._arbol.inorden()

    def reporte_rango(self, desde: int, hasta: int) -> ListaEnlazada[Cliente]:
        """Retorna los clientes con código en [desde, hasta], sin recorrer todo el árbol."""
        return self._arbol.en_rango(Cliente(desde, "", "", ""), Cliente(hasta, "", "", ""))