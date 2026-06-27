# Carpeta: servicios | Archivo: restaurante.py

# Importamos las clases desde la carpeta modelos usando tipado para las listas
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre_local: str, direccion: str):
        """
        Constructor del servicio principal.
        nombre_local: str -> Nombre del negocio.
        direccion: str -> Ubicación física del restaurante.
        """
        self.nombre_local: str = nombre_local
        self.direccion: str = direccion
        
        # REQUISITO: Listas como tipo de dato compuesto para almacenar objetos
        self.lista_productos: list = []
        self.lista_clientes: list = []

    def agregar_producto(self, nuevo_producto: Producto):
        """Método para añadir un plato o bebida al inventario del menú."""
        self.lista_productos.append(nuevo_producto)
        print(f"✅ Producto registrado con éxito: {nuevo_producto.nombre}")

    def registrar_cliente(self, nuevo_cliente: Cliente):
        """Método para registrar un comensal en una mesa del establecimiento."""
        self.lista_clientes.append(nuevo_cliente)
        print(f"✅ Cliente ingresado al sistema: {nuevo_cliente.nombre_completo}")

    def mostrar_informacion_sistema(self):
        """Método para imprimir de forma organizada todo el estado actual en consola."""
        print(f"\n==========================================")
        print(f"🏠 RESTAURANTE: {self.nombre_local.upper()}")
        print(f"📍 DIRECCIÓN: {self.direccion}")
        print(f"==========================================\n")

        print("📋 --- MENÚ DIGITAL DISPONIBLE ---")
        if not self.lista_productos:
            print("No hay productos registrados aún.")
        else:
            for prod in self.lista_productos:
                print(prod)

        print("\n👥 --- CLIENTES EN EL ESTABLECIMIENTO ---")
        if not self.lista_clientes:
            print("No hay clientes registrados en este momento.")
        else:
            for cli in self.lista_clientes:
                print(cli)
        print("\n==========================================")