import flet as ft

# EJERCICIO: Explorador de colores de Flet
#
# Flet usa la paleta de Material Design. Cada color tiene tonos numerados:
#   50 y 100 → muy claros   |   500 → el tono "normal"   |   900 → muy oscuro
#
# En el código se escriben así:  ft.Colors.BLUE_100, ft.Colors.BLUE_500, ft.Colors.BLUE_900
# (Ojo: en Flet 1.x los nombres llevan guion bajo antes del número).
#
# Elige un color y toca cualquier tono para ver el nombre que debes escribir en tu código.

COLORES = ["RED", "PINK", "PURPLE", "DEEP_PURPLE", "INDIGO", "BLUE", "LIGHT_BLUE", "CYAN",
           "TEAL", "GREEN", "LIGHT_GREEN", "LIME", "YELLOW", "AMBER", "ORANGE",
           "DEEP_ORANGE", "BROWN", "GREY", "BLUE_GREY"]
TONOS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900]


def main(page: ft.Page):
    page.title = "Paleta de colores"
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO

    muestras = ft.Row(wrap=True, spacing=10, run_spacing=10)
    seleccion = ft.Text("Toca un tono para ver su nombre", size=16)

    def elegir_tono(e):
        nombre = e.control.data                      # ej: "ft.Colors.BLUE_700"
        seleccion.value = f"Usa en tu código:  {nombre}"
        page.show_dialog(ft.SnackBar(ft.Text(nombre)))

    def mostrar_color(nombre_color: str):
        muestras.controls.clear()
        for tono in TONOS:
            constante = f"{nombre_color}_{tono}"
            color = getattr(ft.Colors, constante)    # ft.Colors.BLUE_700, etc.
            muestras.controls.append(
                ft.Container(
                    width=100,
                    height=80,
                    bgcolor=color,
                    border_radius=10,
                    padding=8,
                    alignment=ft.Alignment.BOTTOM_LEFT,
                    data=f"ft.Colors.{constante}",
                    on_click=elegir_tono,
                    # Texto blanco sobre tonos oscuros, negro sobre tonos claros
                    content=ft.Text(str(tono), weight=ft.FontWeight.BOLD,
                                    color=ft.Colors.WHITE if tono >= 500 else ft.Colors.BLACK),
                )
            )

    def cambiar_color(e: ft.Event[ft.Dropdown]):
        mostrar_color(e.control.value)

    selector = ft.Dropdown(
        label="Color base",
        value="BLUE",
        width=250,
        options=[ft.DropdownOption(key=c, text=c.replace("_", " ").title()) for c in COLORES],
        on_select=cambiar_color,
    )

    mostrar_color("BLUE")

    page.add(
        ft.Text("Explorador de colores", size=28, weight=ft.FontWeight.BOLD),
        selector,
        muestras,
        ft.Divider(),
        seleccion,
    )


ft.run(main)
