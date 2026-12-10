from typing import Generic, Optional, TypeVar

from estructuras.nodo import Nodo

T = TypeVar("T")


class ListaEnlazada(Generic[T]):
    """Lista enlazada simple con referencia al último nodo."""

    def __init__(self) -> None:
        """Crea una lista enlazada vacía."""
        self._cabeza: Optional[Nodo[T]] = None
        self._cola: Optional[Nodo[T]] = None
        self._tamano: int = 0

    def esta_vacia(self) -> bool:
        """Retorna True si la lista está vacía, de lo contrario False."""
        return self._tamano == 0

    def __len__(self) -> int:
        """Retorna cantidad de elementos en la lista."""
        return self._tamano

    def insertar_inicio(self, dato: T) -> None:
        """Agrega un dato al inicio de la lista."""
        nuevo_nodo = Nodo(dato)
        nuevo_nodo._siguiente = self._cabeza
        self._cabeza = nuevo_nodo
        if self._cola is None:
            self._cola = nuevo_nodo
        self._tamano += 1

    def insertar_final(self, dato: T) -> None:
        """Agrega un dato al final de la lista sin recorrerla."""
        nuevo_nodo = Nodo(dato)
        if self.esta_vacia():
            self._cabeza = nuevo_nodo
        else:
            self._cola._siguiente = nuevo_nodo
        self._cola = nuevo_nodo
        self._tamano += 1

    def buscar(self, dato: T) -> int:
        """Busca un dato en la lista y retorna su posición, o -1 si no se encuentra."""
        actual = self._cabeza
        posicion = 0
        while actual is not None:
            if actual._dato == dato:
                return posicion
            actual = actual._siguiente
            posicion += 1
        return -1

    def __str__(self) -> str:
        """Retorna la lista como texto, por ejemplo: 20 -> 10 -> 5."""
        if self.esta_vacia():
            return "(Lista vacía)"
        texto = ""
        actual = self._cabeza
        while actual is not None:
            texto += str(actual._dato)
            if actual is not self._cola:
                texto += " -> "
            actual = actual._siguiente
        return texto

    def obtener(self, posicion: int) -> T:
        """Retorna el dato en la posición pos; lanza IndexError si no es válida."""
        if posicion < 0 or posicion >= self._tamano:
            raise IndexError("Posición invalida")
        actual = self._cabeza 
        for _ in range(posicion):
            actual = actual._siguiente
        return actual._dato

    def insertar_en(self, posicion: int, dato: T) -> None:
            """Inserta un dato en la posición pos; lanza IndexError si no es válida."""
            if posicion < 0 or posicion > self._tamano:
                raise IndexError("Posición invalida")
            if posicion == 0:
                self.insertar_inicio(dato)
            elif posicion == self._tamano:
                self.insertar_final(dato)
            else:
                anterior = self._cabeza
                for _ in range(posicion - 1):
                    anterior = anterior._siguiente
                nuevo_nodo = Nodo(dato)
                nuevo_nodo._siguiente = anterior._siguiente
                anterior._siguiente = nuevo_nodo
                self._tamano += 1

    def eliminar(self, dato: T) -> bool:
            """Elimina la primera aparición del dato; retorna False si no existe."""
            actual = self._cabeza 
            anterior = None 
            while actual is not None:
                if actual._dato == dato:
                    if anterior is None:
                        self._cabeza = actual._siguiente
                    else:
                        anterior._siguiente = actual._siguiente
                    if actual is self._cola:
                        self._cola = anterior
                    self._tamano -= 1
                    return True
                anterior = actual
                actual = actual._siguiente
            return False



