import flet as ft

# EJERCICIO: Navegación profesional con rutas y vistas
#
# Cada pantalla tiene una RUTA, igual que las URL de una página web (o de Laravel):
#   "/"                 → Inicio
#   "/productos"        → Lista de productos
#   "/productos/2"      → Detalle del producto con id 2
#
# page.views es una PILA de pantallas (ft.View). La de arriba es la que se ve.
# Cuando hay una vista encima de otra, el AppBar muestra solo la flecha de "Atrás".
#
# Las 3 piezas del patrón:
#   1. route_change()   → arma la pila de vistas según page.route
#   2. push_route()     → navega a otra ruta (es async: lleva await)
#   3. view_pop()       → atiende la flecha "Atrás": quita la vista de arriba
#
# Tutoriales viejos: page.go("/ruta") se eliminó en Flet 1.0.

PRODUCTOS = {
    1: {"nombre": "Laptop Pro", "precio": 3500000},
    2: {"nombre": "Mouse Inalambrico", "precio": 85000},
    3: {"nombre": "Monitor 4K", "precio": 1800000},
}


def main(page: ft.Page):
    page.title = "Navegación con rutas"

    # ─── Navegar ──────────────────────────────────────────────────
    async def ir_a(ruta: str):
        await page.push_route(ruta)   # cambia page.route y dispara route_change

    # ─── Vistas (pantallas) ───────────────────────────────────────
    def vista_inicio() -> ft.View:
        return ft.View(
            route="/",
            controls=[
                ft.AppBar(title=ft.Text("Inicio")),
                ft.Text("Bienvenido a la tienda", size=24, weight=ft.FontWeight.BOLD),
                ft.Text(f"Ruta actual: {page.route}", color=ft.Colors.GREY),
                ft.FilledButton(
                    content="Ver productos",
                    icon=ft.Icons.INVENTORY,
                    on_click=lambda e: ir_a("/productos"),
                ),
            ],
        )

    def vista_productos() -> ft.View:
        return ft.View(
            route="/productos",
            controls=[
                ft.AppBar(title=ft.Text("Productos")),
                *[
                    ft.ListTile(
                        leading=ft.Icon(ft.Icons.SHOPPING_BAG),
                        title=ft.Text(p["nombre"]),
                        subtitle=ft.Text(f"${p['precio']:,.0f}"),
                        trailing=ft.Icon(ft.Icons.CHEVRON_RIGHT),
                        # la ruta lleva el id, como /productos/{id} en Laravel
                        on_click=lambda e, pid=pid: ir_a(f"/productos/{pid}"),
                    )
                    for pid, p in PRODUCTOS.items()
                ],
            ],
        )

    def vista_detalle(pid: int) -> ft.View:
        producto = PRODUCTOS.get(pid)
        if producto is None:
            cuerpo = [ft.Text("El producto no existe", color=ft.Colors.RED)]
        else:
            cuerpo = [
                ft.Text(producto["nombre"], size=24, weight=ft.FontWeight.BOLD),
                ft.Text(f"Precio: ${producto['precio']:,.0f}", size=18),
                ft.Text(f"Ruta actual: {page.route}", color=ft.Colors.GREY),
            ]
        return ft.View(
            route=f"/productos/{pid}",
            controls=[ft.AppBar(title=ft.Text("Detalle")), *cuerpo],
        )

    # ─── 1. Armar la pila de vistas según la ruta ─────────────────
    def route_change():
        page.views.clear()
        page.views.append(vista_inicio())                 # Inicio siempre está abajo

        partes = page.route.strip("/").split("/")         # "/productos/2" → ["productos", "2"]
        if partes[0] == "productos":
            page.views.append(vista_productos())
            if len(partes) == 2 and partes[1].isdigit():
                page.views.append(vista_detalle(int(partes[1])))

        page.update()

    # ─── 3. Flecha "Atrás" del AppBar ─────────────────────────────
    async def view_pop(e: ft.ViewPopEvent):
        if e.view is not None:
            page.views.remove(e.view)                     # quitar la vista de arriba
            await page.push_route(page.views[-1].route)   # volver a la de abajo

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    route_change()   # construir la pantalla inicial


ft.run(main)
