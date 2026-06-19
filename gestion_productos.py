# Se importa datetime para aplicar descuentos en base a la fecha actual
import datetime

# Clase base que encapsula los atributos comunes de todos los items de la cafeteria

class Producto:
    def __init__(self, nombre, precio, categoria):
        self._nombre = nombre
        self._precio = precio
        self._categoria = categoria

# Se utiliza @property para que nuestros atributos protegidos puedan ser accedidos de forma segura desde otro módulos.

    @property
    def precio(self):
        return self._precio

    @property
    def nombre(self):
        return self._nombre

    def precio_final(self):
        return self._precio

# Esta subclase hereda los atributos de producto y agrega un formato de tamaño y agregado ("para efectos prácticos seria la leche, que cambia el valor del bebestible").

class Bebida(Producto):
    def __init__(self, nombre, precio, categoria, tamaño=None, agregado=None):
        super().__init__(nombre, precio, categoria)
        self._tamaño = tamaño
        self._agregado = agregado

# Método para mostrar la información de la clase bebestible.

    def info(self):
        print(f"Producto : {self._nombre}")
        print(f"Valor : {self._precio}")
        print(f"Categoria : {self._categoria}")
        print(f"Tamaño : {self._tamaño}")
        print(f"Agregado : {self._agregado}")

# Definimos un método que nos indica el precio final de un bebestible que esta sujeto a: lleva leche, tamaño ya sea grande o mediano y si no tamaño alto y retorna el valor total.

    def precio_final(self):
        precio_total = self._precio
        if self._agregado:
            precio_total +=350
        if self._tamaño == "grande":
            return precio_total *2.5
        elif self._tamaño == "mediano":
            return precio_total *1.5
        return precio_total

# Subclase alimento que se agregan los atributos de fecha de caducidad que nos ayudara a dar descuento dependiendo de la fecha, si el alimento se calienta, si requiere cubierto y algún agregado.

class Alimento(Producto):
    def __init__(self, nombre, precio, categoria, fecha_caducidad, calentar=False, cubiertos_y_plato=None, agregado=None):
        super().__init__(nombre, precio, categoria)
        self._fecha_caducidad = fecha_caducidad
        self._calentar = calentar
        self._cubierto_y_plato = cubiertos_y_plato
        self._agregado = agregado

# Igual que en la clase anterior definimos un método que describa el producto
    def info(self):
        print(f"Producto: {self._nombre}")
        print(f"Valor: {self._precio}")
        print(f"Categoria: {self._categoria}")
        print(f"Fecha de vencimiento: {self._fecha_caducidad}")
        print(f"Agregado: {self._agregado}")
        print(f"Se calienta: {self._calentar}")

# Definimos un método donde calcularemos el precio final pero incluyendo un descuento basado en que tan proximo esta a vencer el producto, ej: mismo día o en un dia. Sino retorna precio completo.
    def precio_final(self):
        if self._fecha_caducidad == datetime.date.today():
            return self._precio *0.5
        elif self._fecha_caducidad == datetime.date.today() + datetime.timedelta(days=1):
            return self._precio *0.75
        else:
            return self._precio
