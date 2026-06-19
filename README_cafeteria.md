Sistema de Gestión de Pedidos


Sistema en Python que simula la operación concurrente de una cafetería, procesando pedidos de múltiples clientes en paralelo mediante hilos de ejecución.




📌 Descripción

El proyecto detalla la resolución de un problema de automatización para una cafetería que requiere un manejo eficiente de sus operaciones diarias. El desafio principal radica en la necesidad de procesar múltiples comandas de clientes de forma simultánea, a su vez aplicando promociones y/o descuentos o recargos ya sea por tamaño en bebidas. El objetivo principal es diseñar e implementar un sistema de gestión de pedidos eficiente y escalable, permitiendo que sea susceptible a descuentos y promociones, ademas de un desarrollo modular para proteger los detalles de la implementacion. Por otro lado realizar un programa que maneje simultáneamente múltiples pedidos.

Desarrollado en el contexto de la asignatura Paradigma de la Programación, con foco en aplicar los cuatro pilares de la POO y programación concurrente a un caso de uso del mundo real.


🚀 Funcionalidades


Herencia y polimorfismo: jerarquía Producto → Bebida / Alimento, con lógica de precio sobreescrita en cada subclase.
Encapsulamiento: atributos protegidos expuestos de forma segura vía @property.
Descuentos automáticos por regla de negocio:

Bebidas: precio ajustado según tamaño (grande ×2.5, mediano ×1.5) y agregado (+$350 CLP por leche).
Alimentos: descuento por proximidad de vencimiento (50 % el mismo día · 25 % al día siguiente · precio normal si vence en 2+ días).



Concurrencia con threading: cada pedido se despacha en un hilo independiente, simulando múltiples baristas atendiendo a la vez.
Sincronización con join(): el programa espera a que todos los pedidos finalicen antes de cerrar la cafetería.



🗂️ Estructura del proyecto

good-coffee/
│
├── cafeteria.py           # Módulo principal: instancia productos y pedidos, lanza los hilos
├── gestion_productos.py   # Clases Producto, Bebida y Alimento (lógica de precios y descuentos)
└── gestion_pedidos.py     # Clase Pedido (recepción, cálculo de total y entrega)


🧱 Arquitectura de clases

Producto (base)
├── nombre, precio, categoria
├── precio_final() → precio base
│
├── Bebida (hereda Producto)
│   ├── tamaño, agregado
│   └── precio_final() → aplica multiplicador por tamaño + cargo por leche
│
└── Alimento (hereda Producto)
    ├── fecha_caducidad, calentar, cubiertos_y_plato, agregado
    └── precio_final() → aplica descuento según días para vencer

Pedido
├── cliente, productos[]
├── recibir_pedido() → muestra carrito con precios y descuentos aplicados
└── entregar_pedido() → calcula total y confirma entrega


🛠️ Tecnologías

HerramientaUsoPython 3.xLenguaje principalthreadingProcesamiento concurrente de pedidosdatetimeCálculo de descuentos por fecha de vencimientoPOOHerencia, encapsulamiento, polimorfismo


▶️ Cómo ejecutar

No requiere dependencias externas. Solo necesitas Python 3.

bash# Clonar el repositorio
git clone https://github.com/TU_USUARIO/good-coffee.git
cd good-coffee

# Ejecutar
python cafeteria.py

Salida esperada: el sistema imprimirá en consola el detalle de cada pedido (productos, descuentos aplicados, total a pagar y confirmación de entrega) de forma simultánea para los 6 clientes de ejemplo.


💡 Conceptos aplicados en la práctica

Este proyecto fue desarrollado siguiendo los requisitos de una rúbrica académica. Cada elemento técnico tiene una justificación conceptual concreta:


threading: permite entender cómo la concurrencia modela situaciones reales donde múltiples procesos ocurren al mismo tiempo, como baristas atendiendo pedidos en paralelo.
Polimorfismo en precio_final(): al sobrescribir el método en cada subclase, se entiende cómo una misma interfaz puede comportarse distinto según el tipo de objeto, sin modificar el código que la llama.
@property y atributos protegidos: ejercicio práctico de encapsulamiento, controlando el acceso a los datos internos de cada clase desde módulos externos.
Separación en módulos: refleja el principio de responsabilidad única: cada archivo gestiona una sola área del sistema (productos, pedidos, ejecución principal).



📚 Aprendizajes


Implementación práctica de los cuatro pilares POO en un caso de uso concreto.
Gestión de concurrencia con threading.Thread, start() y join().
Diseño modular separando responsabilidades en archivos independientes (productos, pedidos, main).
Aplicación de lógica de negocio (reglas de descuento) a través de métodos polimórficos.




Proyecto académico · Asignatura: Paradigma de la Programación
