from typing import Generic, TypeVar

from estructuras.cola import Cola

T = TypeVar("T")


class ColaPrioridad(Generic[T]):
    """Cola de dos niveles: los urgentes salen antes que los normales."""

    def __init__(self) -> None:
        """Crea una cola de prioridad vacía."""
        self._urgentes: Cola[T] = Cola()
        self._normales: Cola[T] = Cola()

    def encolar(self, dato: T, urgente: bool = False) -> None:
        """Agrega un elemento a la cola de prioridad."""
        if urgente:
            self._urgentes.encolar(dato)
        else:
            self._normales.encolar(dato)

    def desencolar(self) -> T:
        """Elimina y devuelve el elemento de mayor prioridad."""
        if not self._urgentes.esta_vacia():
            return self._urgentes.desencolar()
        if not self._normales.esta_vacia():
            return self._normales.desencolar()
        raise IndexError("La cola de prioridad está vacía.")

    def esta_vacia(self) -> bool:
        """Devuelve True si la cola de prioridad está vacía."""
        return self._urgentes.esta_vacia() and self._normales.esta_vacia()

    def eliminar(self, dato: T) -> bool:
        """Quita el dato de la cola de prioridad; retorna False si no está."""
        if self._urgentes.eliminar(dato):
            return True
        return self._normales.eliminar(dato)

    def __len__(self) -> int:
        """Devuelve la cantidad de elementos en la cola de prioridad."""
        return len(self._urgentes) + len(self._normales)

    def __str__(self) -> str:
        """Retorna los urgentes y luego los normales, en orden de atención."""
        return f"Urgentes:\n{self._urgentes}\nNormales:\n{self._normales}"
    