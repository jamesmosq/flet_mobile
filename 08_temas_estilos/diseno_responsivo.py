import flet as ft

# EJERCICIO: Diseño responsivo — la misma pantalla en celular, tableta y computador
#
# ResponsiveRow divide el ancho en 12 COLUMNAS virtuales. Cada control dice con `col`
# cuántas de esas 12 columnas ocupa según el tamaño de la pantalla:
#
#   col={SM: 6, MD: 4, XL: 3}
#     celular angosto (< 576 px) → 12 de 12 = 1 tarjeta por fila
#     SM  (desde 576 px)         →  6 de 12 = 2 tarjetas por fila
#     MD  (desde 768 px)         →  4 de 12 = 3 tarjetas por fila
#     XL  (desde 1200 px)        →  3 de 12 = 4 tarjetas por fila
#
# Además, page.on_resize avisa cada vez que cambia el tamaño de la ventana.
# Prueba: corre la app y cambia el ancho de la ventana con el mouse.

PRODUCTOS = [
    ("Laptop Pro", 3500000, ft.Icons.LAPTOP),
    ("Mouse", 85000, ft.Icons.MOUSE),
    ("Teclado", 250000, ft.Icons.KEYBOARD),
    ("Monitor 4K", 1800000, ft.Icons.MONITOR),
    ("Audífonos", 320000, ft.Icons.HEADPHONES),
    ("Cámara web", 190000, ft.Icons.VIDEOCAM),
    ("Parlante", 150000, ft.Icons.SPEAKER),
    ("Tableta", 1200000, ft.Icons.TABLET),
]


def nombre_tamano(ancho: float) -> str:
    """Traduce el ancho en píxeles al nombre del punto de corte."""
    if ancho >= 1200:
        return "XL (computador): 4 por fila"
    if ancho >= 768:
        return "MD (tableta): 3 por fila"
    if ancho >= 576:
        return "SM (celular grande): 2 por fila"
    return "XS (celular): 1 por fila"


def main(page: ft.Page):
    page.title = "Diseño responsivo"
    page.padding = 15
    page.scroll = ft.ScrollMode.AUTO

    indicador = ft.Text(size=14, color=ft.Colors.INDIGO, weight=ft.FontWeight.BOLD)

    def actualizar_indicador(ancho: float):
        indicador.value = f"Ancho: {ancho:.0f} px  →  {nombre_tamano(ancho)}"

    def al_redimensionar(e: ft.PageResizeEvent):
        actualizar_indicador(e.width)

    page.on_resize = al_redimensionar

    tarjetas = ft.ResponsiveRow(
        spacing=10,
        run_spacing=10,
        controls=[
            ft.Container(
                col={
                    ft.ResponsiveRowBreakpoint.SM: 6,
                    ft.ResponsiveRowBreakpoint.MD: 4,
                    ft.ResponsiveRowBreakpoint.XL: 3,
                },
                padding=15,
                border_radius=12,
                bgcolor=ft.Colors.INDIGO_50,
                content=ft.Row(
                    controls=[
                        ft.Icon(icono, size=36, color=ft.Colors.INDIGO),
                        ft.Column(
                            controls=[
                                ft.Text(nombre, weight=ft.FontWeight.BOLD),
                                ft.Text(f"${precio:,.0f}", color=ft.Colors.GREEN_700),
                            ],
                            spacing=2,
                        ),
                    ],
                ),
            )
            for nombre, precio, icono in PRODUCTOS
        ],
    )

    actualizar_indicador(page.width or 0)

    page.add(
        ft.Text("Catálogo responsivo", size=26, weight=ft.FontWeight.BOLD),
        indicador,
        ft.Divider(),
        tarjetas,
    )


ft.run(main)
