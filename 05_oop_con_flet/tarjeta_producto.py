import flet as ft

# EJERCICIO: Componentes reutilizables con clases (custom controls)
#
# En Flet 1.x un componente propio es una clase que HEREDA de un control de Flet
# y se marca con el decorador @ft.control. Así aplicamos lo que ya sabemos de POO:
#
#   - Herencia:    TarjetaProducto ES UN Container (tiene todo lo de un Container).
#   - Composición: TarjetaProducto TIENE una etiqueta, textos y un botón adentro.
#   - Estado:      cada tarjeta recuerda si su producto está en el carrito.
#
# Reglas de @ft.control (funciona como @dataclass):
#   1. Los atributos que se reciben al crear el objeto se declaran CON tipo:
#         nombre: str = ""
#      Python crea el __init__ solo: TarjetaProducto(nombre="Laptop", precio=3500000)
#   2. La configuración inicial va en el método init() (no en __init__).
#   3. No hace falta llamar update(): al terminar un evento, Flet actualiza la pantalla.


@ft.control
class EtiquetaCategoria(ft.Container):
    """Componente pequeño: el texto de la categoría dentro de una "pastilla" de color."""

    texto: str = ""

    def init(self):
        self.content = ft.Text(self.texto, size=11, color=ft.Colors.WHITE)
        self.bgcolor = ft.Colors.BLUE_400
        self.padding = ft.Padding.symmetric(horizontal=8, vertical=3)
        self.border_radius = 20


@ft.control
class TarjetaProducto(ft.Container):
    """Tarjeta de producto reutilizable: se crea una vez y se usa N veces."""

    # Atributos que se reciben al crear la tarjeta (con tipo y valor por defecto)
    nombre: str = ""
    precio: float = 0
    categoria: str = ""
    disponible: bool = True

    def init(self):
        # Estado interno: no se recibe al crear el objeto, empieza siempre en False
        self.en_carrito = False

        # Estilo de la tarjeta (propiedades heredadas de Container)
        self.width = 180
        self.padding = 15
        self.border_radius = 15
        self.border = ft.Border.all(1, ft.Colors.GREY_300)
        self.bgcolor = ft.Colors.WHITE
        self.shadow = ft.BoxShadow(blur_radius=5, color=ft.Colors.GREY_300)

        # Guardamos en atributos los controles que vamos a cambiar después
        self.boton = ft.FilledButton(
            content="Agregar",
            icon=ft.Icons.SHOPPING_CART,
            on_click=self.agregar_al_carrito,
            disabled=not self.disponible,
        )

        self.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        EtiquetaCategoria(texto=self.categoria),   # un componente dentro de otro
                        ft.Text(
                            "Disponible" if self.disponible else "Agotado",
                            size=11,
                            color=ft.Colors.GREEN_700 if self.disponible else ft.Colors.RED_700,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Icon(ft.Icons.INVENTORY_2, size=50, color=ft.Colors.BLUE_GREY_300),
                ft.Text(self.nombre, size=16, weight=ft.FontWeight.BOLD),
                ft.Text(
                    f"${self.precio:,.0f}",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.GREEN if self.disponible else ft.Colors.GREY,
                ),
                self.boton,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
        )

    def agregar_al_carrito(self, e):
        """Método de la clase usado como manejador de evento."""
        self.en_carrito = not self.en_carrito

        if self.en_carrito:
            self.boton.content = "En el carrito"
            self.boton.icon = ft.Icons.CHECK_CIRCLE
            self.boton.bgcolor = ft.Colors.GREEN
            self.boton.color = ft.Colors.WHITE
        else:
            self.boton.content = "Agregar"
            self.boton.icon = ft.Icons.SHOPPING_CART
            self.boton.bgcolor = None   # None = volver al color del tema
            self.boton.color = None


def main(page: ft.Page):
    page.title = "Tienda - Componentes Reutilizables"
    page.bgcolor = ft.Colors.GREY_100
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO

    # Cada tarjeta es un OBJETO de la clase TarjetaProducto, con sus propios datos
    productos = [
        TarjetaProducto(nombre="Laptop Pro", precio=3500000, categoria="Tecnologia"),
        TarjetaProducto(nombre="Mouse Inalambrico", precio=85000, categoria="Accesorios"),
        TarjetaProducto(nombre="Teclado Mecanico", precio=250000, categoria="Accesorios",
                        disponible=False),
        TarjetaProducto(nombre="Monitor 4K", precio=1800000, categoria="Tecnologia"),
    ]

    page.add(
        ft.Text("Nuestra Tienda", size=28, weight=ft.FontWeight.BOLD),
        ft.Text(
            "Cada tarjeta es una instancia de la clase TarjetaProducto",
            size=13, color=ft.Colors.GREY, italic=True,
        ),
        ft.Divider(),
        # Como TarjetaProducto ES un Container, se agrega directo: sin .build()
        ft.Row(controls=productos, wrap=True, spacing=15, run_spacing=15),
    )


ft.run(main)
