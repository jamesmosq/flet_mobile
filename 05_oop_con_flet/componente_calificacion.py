from typing import Callable, Optional

import flet as ft

# EJERCICIO: Widget de estrellas de calificación
#
# Calificacion es un custom control que HEREDA de ft.Row: es una fila de estrellas.
# Cada objeto guarda SU PROPIA calificación (estado), igual que cualquier objeto de POO:
# si tienes 3 productos, tienes 3 objetos Calificacion independientes.
#
# Además avisa a la app cuando el usuario califica (callback al_calificar),
# para que la app pueda, por ejemplo, recalcular el promedio.


@ft.control
class Calificacion(ft.Row):
    """Fila de estrellas que el usuario puede tocar para calificar."""

    valor: int = 0                         # estrellas marcadas al iniciar
    maximo: int = 5                        # cuántas estrellas se muestran
    al_calificar: Optional[Callable] = None

    def init(self):
        self.spacing = 0
        # Una estrella por posición. `data` guarda el número de esa estrella (1, 2, 3...)
        self.controls = [
            ft.IconButton(icon=ft.Icons.STAR_BORDER, icon_color=ft.Colors.AMBER,
                          data=numero, on_click=self.tocar_estrella)
            for numero in range(1, self.maximo + 1)
        ]
        self.pintar()

    def tocar_estrella(self, e):
        # e.control es la estrella que se tocó; su `data` dice qué número es
        self.valor = e.control.data
        self.pintar()
        if self.al_calificar:
            self.al_calificar(self.valor)

    def pintar(self):
        """Llena las estrellas hasta el valor actual y deja vacías las demás."""
        for estrella in self.controls:
            estrella.icon = ft.Icons.STAR if estrella.data <= self.valor else ft.Icons.STAR_BORDER


def main(page: ft.Page):
    page.title = "Calificaciones"
    page.padding = 20

    promedio = ft.Text(size=18, weight=ft.FontWeight.BOLD)
    calificaciones: list[Calificacion] = []

    def actualizar_promedio(_valor=None):
        calificadas = [c.valor for c in calificaciones if c.valor > 0]
        if calificadas:
            promedio.value = f"Promedio: {sum(calificadas) / len(calificadas):.1f} estrellas"
        else:
            promedio.value = "Toca las estrellas para calificar"

    filas = []
    for nombre, inicial in [("Laptop Pro", 4), ("Mouse Inalambrico", 0), ("Monitor 4K", 5)]:
        estrellas = Calificacion(valor=inicial, al_calificar=actualizar_promedio)
        calificaciones.append(estrellas)
        filas.append(
            ft.Row(
                controls=[ft.Text(nombre, size=16, width=180), estrellas],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )
    actualizar_promedio()

    page.add(
        ft.Text("Califica los productos", size=24, weight=ft.FontWeight.BOLD),
        ft.Divider(),
        *filas,
        ft.Divider(),
        promedio,
    )


ft.run(main)
