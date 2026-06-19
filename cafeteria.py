import threading
from gestion_pedidos import Pedido
from gestion_productos import Bebida as be, Alimento as al
import datetime

def Bienvenida():
    print("Bienvenido a cafeteria Good Coffee, que desea ordenar")
    print("---------------------")


# productos

# Listado de bebestibles usados para ejemplificar.
latte = be("Cafe Latte", 1500, "Bebida Fría", tamaño="grande")
Mocha = be("Cafe Mocha", 1800, "Bebida Caliente", tamaño="mediano")
Americano = be("Cafe Americano", 1000, "Bebida Caliente", tamaño="alto", agregado="leche")
Cortado = be("Cafe Cortado", 1000, "Bebida Caliente", tamaño="alto")
espresso = be("Cafe Espresso", 1000, "Bebida Caliente", tamaño="alto", agregado="leche")

hoy = datetime.date.today()
mañana = hoy + datetime.timedelta(days=1)
fecha_lejana = hoy + datetime.timedelta(days=15)    # Productos con una fecha de vencimiento superior a dos días a la fecha.

# Listado de alimentos para ejemplificar.
Pan_jamon_queso = al("Croissant Jamón Queso", 4000, "Salados", fecha_caducidad=hoy, calentar=True, agregado= "sal")
Pie_de_limon = al("Pie De Limón", 3500, "Bollería", fecha_caducidad=fecha_lejana, cubiertos_y_plato=True) 
Galletas = al("Galletas", 2500, "Bollería", fecha_caducidad=mañana)
Wraps = al("Wrap De Pollo", 4500, "Almuerzos Rápidos", fecha_caducidad=mañana, calentar=True)
Salad = al("Ensalada Cesar", 5000, "Almuerzo Rápidos", fecha_caducidad=hoy, cubiertos_y_plato=True)

# Listado de pedidos
pedidos = [

        Pedido("Pedro", [latte]),
        Pedido("Miguel", [Pan_jamon_queso, Mocha]),
        Pedido("Cristobal", [Americano, Wraps]),
        Pedido("Kevin", [Salad, Pie_de_limon, Mocha]),
        Pedido("Belén", [Pie_de_limon, espresso]),
        Pedido("Kobeni", [Cortado, Galletas])

]

# Definimos una función para que empaquete ambos métodos asi puedan ser ejecutados por un hilo.

def orden(pedido):
    pedido.recibir_pedido()
    return pedido.entregar_pedido()

Bienvenida()

# Variable cajero en donde entraran nuestros hilos
cajero = []

# Lista dinámica de threads
# Para una variable pedido en pedidos, nuestro barista recibirá la orden y la ejecutara de manera simultanea.

for pedido in pedidos:
    barista = threading.Thread(target=orden, args=(pedido,))
    cajero.append(barista)
    barista.start()

# Hacemos join para que las acciones de nuestros baristas terminen de forma simultanea antes de cerrar la cafeteria.

for barista in cajero:
    barista.join()

print(" ------------\nNo hay más ordenes se cierra la cafeteria.")