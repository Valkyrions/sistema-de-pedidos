import time

# Clase que gestiona el estado de una orden. Vinculando un cliente con su producto.
class Pedido:
    def __init__(self, cliente, productos):
        self._cliente = cliente
        self._productos = productos

# Este método recibe el pedido lo agrega a un carrito, indica para quien es el pedido y para cada producto seleccionado por el cliente, nos retorna su nombre junto con su valor ("valor ya aplicado el descuento."). Ademas nos va a indicar que producto estaba con descuento.

    def recibir_pedido(self):
        carrito = f"Pedido recibido a nombre de {self._cliente} con los siguientes productos: "
        for producto in self._productos:
            precio_normal = producto.precio
            valor_cobrado = producto.precio_final()
            carrito += f"\n -{producto.nombre}: ${valor_cobrado} CLP"
            if valor_cobrado < precio_normal:
                carrito += f"\n - Producto : {producto.nombre} tiene un descuento aplicado, precio normal: $ {precio_normal} CLP, precio con descuento: ${valor_cobrado} CLP\n"
                print(carrito)

# Este método entrega el pedido, calcula el total del carrito del cliente, indica cuanto es el monto a pagar y un mensaje de que el pedido fue entregado con éxito.
# time.sleep se implementa para que haya un tiempo antes de cada acción.

    def entregar_pedido(self):
        pago_total = sum(item.precio_final() for item in self._productos)
        time.sleep(5)
        print(f"El total a pagar para {self._cliente} seria de $ {pago_total}")
        time.sleep(3)
        print("Pago Exitoso, que tenga un buen día")
        time.sleep(5)
        print(f"El pedido de {self._cliente} ha sido entregado")