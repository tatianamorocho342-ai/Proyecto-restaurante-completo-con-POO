# Sistema de Gestión: Restaurante App

## Autor
Tatiana Morocho

## Descripción del Proyecto
Este proyecto es una aplicación modular desarrollada en Python diseñada para gestionar productos de un restaurante (platillos y bebidas). El sistema implementa los principios fundamentales de la Programación Orientada a Objetos (POO) para garantizar un código organizado, escalable y mantenible. Como se puede observar en la evidencia del sistema en ejecución (image_f23ae2.png), el programa procesa correctamente una lista de productos y muestra sus detalles de forma diferenciada.

## Estructura del Proyecto
El proyecto sigue una arquitectura modular para separar responsabilidades:
* `modelos/`: Contiene las clases principales (`producto.py`, `platillo.py`, `bebida.py`) que definen la estructura de datos.
* `servicios/`: Contiene `restaurante.py`, la clase encargada de la lógica de negocio y administración de la lista de productos.
* `main.py`: Punto de entrada que ejecuta el sistema y demuestra su funcionalidad.

## Aplicación de Principios POO
* **Herencia:** Se utiliza una clase padre `Producto` de la cual heredan `Platillo` y `Bebida`, permitiendo reutilizar atributos comunes como el nombre y el precio.
* **Encapsulación:** El atributo `__precio` en la clase `Producto` está protegido contra acceso directo, utilizando métodos de acceso (`getter`) y modificación (`setter`) que incluyen validaciones para asegurar que el precio sea siempre mayor a cero.
* **Polimorfismo:** Se ha sobrescrito el método `mostrar_informacion()` en cada clase hija. Esto permite que el sistema ejecute el comportamiento específico de cada tipo de objeto al recorrer la lista de productos, tal como se muestra en image_f23ae2.png.

## Reflexión
La aplicación de los principios de POO en proyectos modulares es fundamental porque permite que el código sea más robusto y fácil de actualizar. Al separar la lógica en clases y módulos, podemos añadir nuevas funcionalidades o tipos de productos sin alterar el código existente, lo que reduce la complejidad y mejora la calidad del software a largo plazo.