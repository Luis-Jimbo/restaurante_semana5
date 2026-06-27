# Archivo: main.py (Punto de arranque oficial del sistema)

# REQUISITO: Utilizar correctamente las importaciones entre archivos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

if __name__ == "__main__":
    print("=== INICIALIZANDO SISTEMA DE GESTIÓN (SEMANA 5) ===\n")

    # 1. Creamos el objeto del servicio principal
    # Usamos identificadores descriptivos y tipos de datos str
    mi_restaurante = Restaurante("Asadero Amazonía", "Av. Alberto Zambrano, Puyo")

    # 2. REQUISITO: Crear al menos dos objetos de cada modelo (Producto)
    # Se usan tipos de datos explícitos: str, float, int, bool
    producto1 = Producto(nombre="Maito de Pescado", precio=7.50, cantidad_stock=15, disponible=True)
    producto2 = Producto(nombre="Chicha de Chonta", precio=1.50, cantidad_stock=20, disponible=True)
    producto3 = Producto(nombre="Volquetero Amazónico", precio=5.00, cantidad_stock=0, disponible=False)

    # 3. REQUISITO: Crear al menos dos objetos de cada modelo (Cliente)
    # Se usan tipos de datos explícitos: str, int, bool
    cliente1 = Cliente(cedula="1600123456", nombre_completo="Carlos Mendoza", numero_mesa=4, es_frecuente=True)
    cliente2 = Cliente(cedula="1722987654", nombre_completo="Ana Palacios", numero_mesa=2, es_frecuente=False)

    print("--- CARGANDO DATOS EN LAS LISTAS COMPUESTAS ---")
    # 4. REQUISITO: Agregar los objetos creados a las listas administradas por el servicio
    mi_restaurante.agregar_producto(producto1)
    mi_restaurante.agregar_producto(producto2)
    mi_restaurante.agregar_producto(producto3) # Este saldrá como agotado

    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # 5. REQUISITO: Mostrar la información registrada de forma organizada en consola
    mi_restaurante.mostrar_informacion_sistema()