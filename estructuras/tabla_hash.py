from typing import Generic, TypeVar

from estructuras.lista_enlazada import ListaEnlazada

V = TypeVar("V")


def _es_primo(n: int) -> bool:
    """Indica si n es un número primo."""
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True


def _siguiente_primo(n: int) -> int:
    """Retorna el primer primo mayor que n."""
    n += 1
    while not _es_primo(n):
        n += 1
    return n


class _Entrada(Generic[V]):
    """Par llave-valor que se guarda en una cadena de la tabla."""

    def __init__(self, clave: int, valor: V) -> None:
        """Crea la entrada con su llave y su valor."""
        self._clave: int = clave
        self._valor: V = valor

    def __str__(self) -> str:
        """Retorna la entrada como llave=valor."""
        return f"{self._clave}={self._valor}"


class TablaHash(Generic[V]):
    """Tabla hash con llave entera y encadenamiento."""

    def __init__(self, capacidad: int = 11) -> None:
        """Crea la tabla con la capacidad inicial (11 por defecto)."""
        self._capacidad: int = capacidad
        self._tabla = [None] * capacidad
        self._tamano: int = 0

    def _indice(self, clave: int) -> int:
        """Función hash: posición de la llave en el arreglo."""
        return clave % self._capacidad

    def factor_carga(self) -> float:
        """Retorna elementos / capacidad."""
        return self._tamano / self._capacidad

    def __len__(self) -> int:
        """Retorna cuántos elementos hay en la tabla."""
        return self._tamano

    def insertar(self, clave: int, valor: V) -> None:
        """Inserta o actualiza un par llave-valor; redimensiona si hace falta."""
        indice = self._indice(clave)
        if self._tabla[indice] is None:
            self._tabla[indice] = ListaEnlazada()
        actual = self._tabla[indice]._cabeza
        while actual is not None:
            if actual._dato._clave == clave:
                actual._dato._valor = valor
                return
            actual = actual._siguiente
        self._tabla[indice].insertar_final(_Entrada(clave, valor))
        self._tamano += 1
        if self.factor_carga() > 0.75:
            self._redimensionar()

    def buscar(self, clave: int) -> V | None:
        """Retorna el valor de la llave o None si no existe."""
        cadena = self._tabla[self._indice(clave)]
        if cadena is None:
            return None
        actual = cadena._cabeza
        while actual is not None:
            if actual._dato._clave == clave:
                return actual._dato._valor
            actual = actual._siguiente
        return None

    def eliminar(self, clave: int) -> bool:
        """Elimina la entrada con esa llave; retorna False si no existe."""
        cadena = self._tabla[self._indice(clave)]
        if cadena is None:
            return False
        actual = cadena._cabeza
        while actual is not None:
            if actual._dato._clave == clave:
                cadena.eliminar(actual._dato)
                self._tamano -= 1
                return True
            actual = actual._siguiente
        return False

    def _redimensionar(self) -> None:
        """Pasa al siguiente primo mayor que el doble y reubica todas las entradas."""
        antigua = self._tabla
        capacidad_anterior = self._capacidad
        self._capacidad = _siguiente_primo(capacidad_anterior * 2)
        self._tabla = [None] * self._capacidad
        for i in range(capacidad_anterior):
            if antigua[i] is not None:
                actual = antigua[i]._cabeza
                while actual is not None:
                    entrada = actual._dato
                    indice = self._indice(entrada._clave)
                    if self._tabla[indice] is None:
                        self._tabla[indice] = ListaEnlazada()
                    self._tabla[indice].insertar_final(entrada)
                    actual = actual._siguiente

    def __str__(self) -> str:
        """Retorna la tabla como texto, una posición ocupada por línea."""
        texto = ""
        for i in range(self._capacidad):
            if self._tabla[i] is not None and not self._tabla[i].esta_vacia():
                texto += f"{i}: {self._tabla[i]}\n"
        if texto == "":
            return "(Tabla vacía)"
        return texto