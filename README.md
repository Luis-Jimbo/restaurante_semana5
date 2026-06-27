# Sistema de Gestión de Restaurante - Programación Orientada a Objetos (Semana 5)

Este repositorio contiene el desarrollo práctico de la Semana 5, enfocado en la aplicación estricta de convenciones de nombres, tipado de datos explícito y modularidad en Python.

## Información del Estudiante
* **Nombre Completo:** Luis Jimbo
* **Asignatura:** Programación Orientada a Objetos
* **Institución:** Universidad Estatal Amazónica (UEA)

---

## Estructura Modular del Proyecto
El proyecto se organizó utilizando paquetes explícitos mediante archivos `__init__.py`:
* **`modelos/producto.py`**: Define la entidad con tipado explícito (`str`, `float`, `int`, `bool`).
* **`modelos/cliente.py`**: Gestiona la información de los comensales y su estado en el local.
* **`servicios/restaurante.py`**: Actúa como controlador central, administrando los datos mediante listas compuestas.
* **`main.py`**: Punto de entrada del programa donde se instancian los objetos y se ejecuta la lógica.

---

## Reflexión Académica sobre el Desarrollo

### 1. Importancia de Identificadores Descriptivos y Convenciones
El uso de nombres claros (como `cantidad_stock` en lugar de una simple `x`) y el respeto a las convenciones de Python (`PascalCase` para clases y `snake_case` para variables/métodos) es fundamental. Esto garantiza que el código sea autodocumentado, permitiendo que cualquier otro desarrollador o docente entienda la responsabilidad de cada componente sin necesidad de explicaciones externas.

### 2. Uso de Tipos de Datos Adecuados y Anotaciones de Tipo
La inclusión de anotaciones de tipo (`nombre: str`, `precio: float`) eleva la calidad del software. Permite prevenir errores en la manipulación de datos en etapas tempranas del desarrollo y asegura que los atributos lógicos (`bool`) o numéricos se comporten exactamente como el negocio lo requiere.

### 3. Listas como Tipo de Dato Compuesto en Proyectos Modulares
Las listas dentro de una arquitectura modular permiten centralizar el almacenamiento de múltiples instancias de objetos de manera dinámica. Al separar los modelos de los servicios, logramos un acoplamiento débil; la clase `Restaurante` puede gestionar colecciones de `Producto` o `Cliente` de forma independiente, facilitando el mantenimiento y la escalabilidad del sistema.
