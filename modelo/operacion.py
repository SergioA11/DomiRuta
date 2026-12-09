from typing import Any

class Operacion:

    def __init__(self, tipo:str, dato_afectado:Any, estado_anterior:Any) -> None:
        """Crea una operación con su tipo, el dato afectado y el estado previo."""
        self._tipo: str = tipo
        self._dato_afectado: Any = dato_afectado
        self._estado_anterior: Any = estado_anterior

    def __str__(self) -> str:
        """resumen de la operacion"""
        return f"{self._tipo}:{self._dato_afectado}"