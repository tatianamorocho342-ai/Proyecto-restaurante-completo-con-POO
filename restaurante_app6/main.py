from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

mi_restaurante = Restaurante()

p1 = Platillo("Lomo Saltado", 15.50, 600)
p2 = Platillo("Ensalada Cesar", 10.00, 300)
b1 = Bebida("Jugo de Naranja", 4.00, 500)
b2 = Bebida("Coca Cola", 2.50, 350)

mi_restaurante.agregar_producto(p1)
mi_restaurante.agregar_producto(p2)
mi_restaurante.agregar_producto(b1)
mi_restaurante.agregar_producto(b2)

mi_restaurante.mostrar_menu()