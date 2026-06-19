# Sistema de Gestión de Pedidos para Cafetería

Sistema en Python que simula la operación de una cafetería, gestionando pedidos de múltiples clientes de forma simultánea.

## Funcionalidades
- Clases de productos (`Bebida`, `Alimento`) con herencia desde una clase base `Producto`
- Cálculo de precio final con descuentos automáticos: por fecha de vencimiento (alimentos) o por tamaño/agregados (bebidas)
- Encapsulamiento de atributos mediante `@property`
- Procesamiento concurrente de pedidos con `threading`, simulando varios baristas atendiendo pedidos en paralelo

## Tecnologías
Python · Programación Orientada a Objetos (herencia, encapsulamiento, polimorfismo) · threading · datetime

## Estructura del proyecto
- `cafeteria.py` — módulo principal: define los productos y pedidos de ejemplo, y lanza los hilos de atención
- `gestion_productos.py` — clases `Producto`, `Bebida` y `Alimento`
- `gestion_pedidos.py` — clase `Pedido` (recepción y entrega del pedido)

## Cómo ejecutar
```bash
python cafeteria.py
```

## Aprendizajes
Proyecto desarrollado para la asignatura Paradigma de la Programación, enfocado en aplicar POO y concurrencia a un caso de uso real: la atención simultánea de múltiples clientes en una cafetería.
