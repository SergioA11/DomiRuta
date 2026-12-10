from typing import Generic, Optional, TypeVar

from estructuras.nodo import Nodo

T = TypeVar("T")


class Cola(Generic[T]):
    """Cola (FIFO) implementada con nodos enlazados."""

    def __init__(self) -> None:
        """Crea una cola vacía."""
        self._frente: Optional[Nodo[T]] = None
        self._final: Optional[Nodo[T]] = None
        self._tamano: int = 0

    def esta_vacia(self) -> bool:
        """Retorna True si la cola no tiene elementos."""
        return self._tamano == 0

    def __len__(self) -> int:
        """Retorna cuántos elementos hay en la cola."""
        return self._tamano

    def encolar(self, dato: T) -> None:
        """Agrega un elemento al final de la cola."""
        nuevo_nodo = Nodo(dato)
        if self.esta_vacia():
            self._frente = nuevo_nodo
        else:
            self._final._siguiente = nuevo_nodo
        self._final = nuevo_nodo
        self._tamano += 1

    def desencolar(self) -> T:
        """Quita y retorna el elemento del frente; lanza IndexError si está vacía."""
        if self.esta_vacia():
            raise IndexError("Cola vacía.")
        dato = self._frente._dato
        self._frente = self._frente._siguiente
        if self._frente is None:
            self._final = None
        self._tamano -= 1
        return dato

    def frente(self) -> T:
        """Retorna el elemento del frente sin quitarlo; lanza IndexError si está vacía."""
        if self.esta_vacia():
            raise IndexError("Cola vacía.")
        return self._frente._dato

    def eliminar(self, dato: T) -> bool:
        """Quita la primera aparición del dato manteniendo el orden; False si no está."""
        encontrado = False
        auxiliar: Cola[T] = Cola()
        while not self.esta_vacia():
            actual = self.desencolar()
            if not encontrado and actual == dato:
                encontrado = True
            else:
                auxiliar.encolar(actual)
        while not auxiliar.esta_vacia():
            self.encolar(auxiliar.desencolar())
        return encontrado

    def __str__(self) -> str:
        """Retorna la cola como texto, un elemento por línea, del frente al final."""
        if self.esta_vacia():
            return "(Cola vacía)"
        texto = ""
        actual = self._frente
        while actual is not None:
            texto += str(actual._dato)
            if actual._siguiente is not None:
                texto += "\n"
            actual = actual._siguiente
        return texto