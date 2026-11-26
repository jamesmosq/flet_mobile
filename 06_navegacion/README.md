# 06 - Navegación: Moverse entre pantallas

## ¿Cómo funciona la navegación en una app?

Cuando usas una app en tu celular, puedes ir de la pantalla principal al perfil, de ahí a la configuración, y volver. Eso es navegación.

En Flet tienes dos formas de hacer esto:

---

## Forma 1: Cambiar el contenido de la página (más simple)

La idea es tener una "zona de contenido" en la página que cambia según la pantalla activa. Es como cambiar las diapositivas de una presentación.

```python
contenido = ft.Column()  # Zona de contenido central

def mostrar_inicio(e):
    contenido.controls.clear()
    contenido.controls.append(ft.Text("Pantalla de inicio"))
    page.update()

def mostrar_perfil(e):
    contenido.controls.clear()
    contenido.controls.append(ft.Text("Pantalla de perfil"))
    page.update()
```

---

## Forma 2: Rutas con `page.push_route()` (más profesional)

Flet tiene un sistema de rutas parecido al de los navegadores web. Cada pantalla tiene una ruta (como una URL).

```python
# Definir qué mostrar en cada ruta: la pila de vistas se arma según page.route
def route_change():
    page.views.clear()
    page.views.append(ft.View(route="/", controls=[PantallaInicio()]))

    if page.route == "/perfil":
        # Se apila ENCIMA del inicio: el AppBar mostrará la flecha de "Atrás"
        page.views.append(ft.View(route="/perfil", controls=[PantallaPerfil()]))

    page.update()

# El botón "Atrás" del AppBar quita la vista de arriba
async def view_pop(e):
    if e.view is not None:
        page.views.remove(e.view)
        await page.push_route(page.views[-1].route)

page.on_route_change = route_change
page.on_view_pop = view_pop
route_change()  # construir la pantalla inicial
```

Para navegar a otra pantalla (la función que lo hace debe ser `async def`):
```python
async def ir_a_perfil(e):
    await page.push_route("/perfil")
```

Para volver atrás, el usuario toca la flecha del `AppBar` y se ejecuta `view_pop`.

> **Tutoriales viejos:** `page.go("/ruta")` se eliminó en Flet 1.0. Hoy se usa `await page.push_route("/ruta")`.

---

## NavigationBar — La barra de navegación inferior

Es la barra con íconos en la parte de abajo que ves en la mayoría de apps de celular.

```python
ft.NavigationBar(
    destinations=[
        ft.NavigationBarDestination(icon=ft.Icons.HOME, label="Inicio"),
        ft.NavigationBarDestination(icon=ft.Icons.PERSON, label="Perfil"),
        ft.NavigationBarDestination(icon=ft.Icons.SETTINGS, label="Config"),
    ],
    on_change=cambiar_pantalla
)
```

---

## Ejercicios en esta carpeta

| Archivo | Descripción |
|---|---|
| `navegacion_simple.py` | Navegación básica cambiando contenido |
| `navegacion_con_rutas.py` | Navegación profesional con rutas (`page.push_route()`), incluida una ruta con id: `/productos/2` |
| `app_con_navbar.py` | App con barra de navegación inferior (estilo móvil) |

---

## Reto

En `app_con_navbar.py`, agrega una cuarta pantalla de "Notificaciones" con un ícono de campanita y una lista de 3 notificaciones de ejemplo.
