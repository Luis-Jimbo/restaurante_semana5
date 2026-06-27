# Carpeta: modelos | Archivo: cliente.py

class Cliente:
    def __init__(self, cedula: str, nombre_completo: str, numero_mesa: int, es_frecuente: bool):
        """
        Constructor de la clase Cliente con tipos de datos sugeridos por el docente.
        cedula: str -> Identificación única en texto.
        nombre_completo: str -> Nombre del cliente.
        numero_mesa: int -> Número entero para la ubicación.
        es_frecuente: bool -> Estado lógico (True si visita seguido el local).
        """
        self.cedula: str = cedula
        self.nombre_completo: str = nombre_completo
        self.numero_mesa: int = numero_mesa
        self.es_frecuente: bool = es_frecuente

    def __str__(self) -> str:
        """Método especial para mostrar los datos descriptivos del cliente."""
        tipo_cliente: str = "Cliente VIP" if self.es_frecuente else "Cliente Regular"
        return f"👤 {self.nombre_completo} (CI: {self.cedula}) | Mesa: {self.numero_mesa} | Tipo: {tipo_cliente}"