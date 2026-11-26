from typing import Callable, Optional

import flet as ft

# EJERCICIO: App de lista de tareas usando clases
#
# Cada tarea es un OBJETO de la clase ItemTarea, un custom control que:
#   - HEREDA de ft.Container (es una caja con borde y fondo)
#   - TIENE un Checkbox, un texto y un botón de eliminar (composición)
#   - GUARDA su propio estado: si está completada o no
#
# ¿Cómo se entera la app de lo que pasa dentro de una tarea?
#   Con CALLBACKS: al crear la tarea le pasamos funciones (al_cambiar, al_eliminar)
#   y la tarea las llama cuando el usuario la marca o la elimina.
#   Así la tarea no necesita conocer la lista ni el contador: solo avisa.


@ft.control
class ItemTarea(ft.Container):
    """Una tarea de la lista."""

    texto: str = ""
    # Funciones que la app le pasa a la tarea para que avise lo que pasó
    al_cambiar: Optional[Callable] = None
    al_eliminar: Optional[Callable] = None

    def init(self):
        self.completada = False

        self.casilla = ft.Checkbox(value=False, on_change=self.cambiar_estado)
        self.etiqueta = ft.Text(self.texto, size=16, expand=True)

        self.content = ft.Row(
            controls=[
                self.casilla,
                self.etiqueta,
                ft.IconButton(
                    ft.Icons.DELETE_OUTLINE,
                    icon_color=ft.Colors.RED_300,
                    tooltip="Eliminar tarea",
                    on_click=self.eliminar,
                ),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )
        self.bgcolor = ft.Colors.WHITE
        self.padding = ft.Padding.symmetric(horizontal=15, vertical=8)
        self.border_radius = 10
        self.border = ft.Border.all(1, ft.Colors.GREY_200)

    def cambiar_estado(self, e):
        self.completada = self.casilla.value
        # Tachar y aclarar el texto cuando la tarea está completada
        self.etiqueta.color = ft.Colors.GREY_400 if self.completada else None
        self.etiqueta.style = ft.TextStyle(
            decoration=ft.TextDecoration.LINE_THROUGH if self.completada
            else ft.TextDecoration.NONE
        )
        if self.al_cambiar:
            self.al_cambiar()            # avisar a la app (para el contador)

    def eliminar(self, e):
        if self.al_eliminar:
            self.al_eliminar(self)       # la tarea se pasa a sí misma


def main(page: ft.Page):
    page.title = "Lista de Tareas"
    page.bgcolor = ft.Colors.GREY_100
    page.padding = 20

    lista_ui = ft.Column(spacing=8)
    contador = ft.Text(size=13, color=ft.Colors.GREY)

    def actualizar_contador():
        # lista_ui.controls contiene los objetos ItemTarea: les preguntamos su estado
        tareas = lista_ui.controls
        completadas = sum(1 for t in tareas if t.completada)
        pendientes = len(tareas) - completadas
        contador.value = f"{pendientes} pendiente(s) — {completadas} completada(s)"

    def eliminar_tarea(tarea: ItemTarea):
        lista_ui.controls.remove(tarea)
        actualizar_contador()

    def crear_tarea(texto: str) -> ItemTarea:
        return ItemTarea(texto=texto, al_cambiar=actualizar_contador, al_eliminar=eliminar_tarea)

    async def agregar_tarea(e):
        texto = campo_nueva_tarea.value.strip()
        if not texto:
            return
        lista_ui.controls.append(crear_tarea(texto))
        campo_nueva_tarea.value = ""
        actualizar_contador()
        page.update()
        # focus() deja el cursor listo para escribir la siguiente tarea.
        # En Flet 1.x es asíncrono: lleva `await`, por eso la función es `async def`.
        await campo_nueva_tarea.focus()

    campo_nueva_tarea = ft.TextField(
        label="Nueva tarea...",
        expand=True,
        on_submit=agregar_tarea,
    )

    boton_agregar = ft.FilledButton(
        content="Agregar",
        icon=ft.Icons.ADD,
        on_click=agregar_tarea,
        bgcolor=ft.Colors.BLUE,
        color=ft.Colors.WHITE,
    )

    # Tareas de ejemplo al inicio
    for texto_inicial in ["Leer el README de cada carpeta", "Correr todos los ejercicios",
                          "Modificar los retos"]:
        lista_ui.controls.append(crear_tarea(texto_inicial))
    actualizar_contador()

    page.add(
        ft.Text("Mi Lista de Tareas", size=28, weight=ft.FontWeight.BOLD),
        contador,
        ft.Divider(),
        ft.Row(controls=[campo_nueva_tarea, boton_agregar]),
        ft.Divider(height=10),
        lista_ui,
    )


ft.run(main)
