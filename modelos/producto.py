# Carpeta: modelos | Archivo: producto.py

class Producto:
    def __init__(self, nombre: str, precio: float, cantidad_stock: int, disponible: bool):
        """
        Constructor de la clase Producto usando anotaciones de tipo obligatorias.
        nombre: str -> Texto descriptivo del plato o bebida.
        precio: float -> Número decimal para el costo.
        cantidad_stock: int -> Número entero para las porciones disponibles.
        disponible: bool -> Verdadero/Falso si se puede ordenar en el momento.
        """
        self.nombre: str = nombre
        self.precio: float = precio
        self.cantidad_stock: int = cantidad_stock
        self.disponible: bool = disponible

    def __str__(self) -> str:
        """Método especial para representar el producto como texto organizado."""
        estado: str = "Disponible" if self.disponible else "Agotado"
        return f"🍔 {self.nombre} | Precio: ${self.precio:.2f} | Stock: {self.cantidad_stock} unds. [{estado}]"