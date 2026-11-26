# 05 - POO con Flet: Tus clases de Python en la UI

## ¿Recuerdas las clases de Python?

En el curso viste que una clase es un "molde" para crear objetos. Por ejemplo:

```python
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        return f"Hola, soy {self.nombre}"
```

En Flet aplicas exactamente lo mismo para crear **componentes de UI reutilizables** (en Flet se llaman *custom controls*). En lugar de repetir el mismo bloque de código para cada tarjeta, creas una clase y la instancias cuantas veces quieras.

---

## Custom controls en Flet 1.x: `@ft.control`

Todos los controles de Flet (`ft.Text`, `ft.Container`, `ft.Row`...) son **clases**. Un custom control es una clase tuya que **hereda** de uno de ellos y se marca con el decorador `@ft.control`:

```python
import flet as ft


@ft.control
class TarjetaProducto(ft.Container):
    # 1. Atributos que se reciben al crear el objeto: CON tipo y valor por defecto
    nombre: str = ""
    precio: float = 0

    # 2. init() es el "constructor": aquí se arma el componente
    def init(self):
        self.padding = 15
        self.border_radius = 10
        self.border = ft.Border.all(1, ft.Colors.GREY)
        self.content = ft.Column([
            ft.Text(self.nombre, size=18, weight=ft.FontWeight.BOLD),
            ft.Text(f"${self.precio:,.0f}", color=ft.Colors.GREEN),
        ])


def main(page: ft.Page):
    # 3. Se crea como cualquier objeto y se agrega directo a la página
    page.add(
        TarjetaProducto(nombre="Laptop", precio=2500000),
        TarjetaProducto(nombre="Mouse", precio=80000),
    )


ft.run(main)
```

`@ft.control` funciona como `@dataclass`: con los atributos declarados con tipo, Python crea el `__init__` por ti. Por eso se puede escribir `TarjetaProducto(nombre="Laptop", precio=2500000)` sin haber escrito un `__init__`.

### Las tres reglas

| Regla | Bien | Mal |
|---|---|---|
| Los atributos llevan **tipo** | `nombre: str = ""` | `nombre = ""` (no se convierte en parámetro) |
| Las listas y objetos por defecto usan `field(default_factory=...)` | `items: list = field(default_factory=list)` | `items: list = []` |
| La configuración inicial va en `init()` | `def init(self):` | `def __init__(self):` |

> Si un atributo de tu componente "no hace nada", revisa primero si le falta el tipo.

---

## Herencia y composición en un mismo componente

| Concepto de POO | En el componente | Ejemplo |
|---|---|---|
| **Herencia** ("es un") | La clase hereda de un control de Flet | `TarjetaProducto` **es un** `Container`: tiene `padding`, `bgcolor`, `border`... |
| **Composición** ("tiene un") | El componente contiene otros controles | `TarjetaProducto` **tiene** textos, un ícono y un botón |
| **Estado** | Atributos que cambian con el uso | `self.en_carrito`, `self.completada`, `self.valor` |
| **Métodos** | Manejadores de eventos del componente | `on_click=self.agregar_al_carrito` |

Un componente puede usar otros componentes: en `tarjeta_producto.py`, la `TarjetaProducto` tiene adentro una `EtiquetaCategoria`, que también es un custom control.

---

## ¿Y el `update()`?

En Flet 1.x **no hace falta llamarlo** en los eventos: cuando termina un método como `agregar_al_carrito`, Flet actualiza la pantalla solo.

```python
def agregar_al_carrito(self, e):
    self.en_carrito = not self.en_carrito
    self.boton.content = "En el carrito" if self.en_carrito else "Agregar"
    # no hace falta self.update(): Flet actualiza al terminar el evento
```

Solo se llama a mano cuando quieres mostrar un cambio **en la mitad** de un proceso (por ejemplo, un "Cargando..." antes de esperar la respuesta de una API, módulo 12) o cuando el cambio ocurre fuera de un evento.

---

## Comunicar el componente con la app: callbacks

Un componente no debería conocer el resto de la app. Si necesita avisar algo, la app le pasa una **función** al crearlo y el componente la llama:

```python
@ft.control
class ItemTarea(ft.Container):
    texto: str = ""
    al_eliminar: Optional[Callable] = None   # la app pone aquí una función

    def eliminar(self, e):
        if self.al_eliminar:
            self.al_eliminar(self)            # "app, me eliminaron"

# En la app:
ItemTarea(texto="Estudiar", al_eliminar=eliminar_tarea)
```

---

## Métodos del ciclo de vida

| Método | Cuándo se ejecuta | Para qué sirve |
|---|---|---|
| `init()` | Al crear el objeto | Armar los controles hijos |
| `build()` | Cuando el control ya tiene `self.page` | Decidir algo según la plataforma |
| `did_mount()` | Después de aparecer en pantalla | Cargar datos de una API |
| `will_unmount()` | Antes de salir de la pantalla | Detener tareas, limpiar |

---

## Ejercicios en esta carpeta

| Archivo | Descripción |
|---|---|
| `tarjeta_producto.py` | Componentes `TarjetaProducto` y `EtiquetaCategoria`: herencia, composición y estado (carrito) |
| `lista_tareas.py` | App de tareas: cada tarea es un objeto `ItemTarea` que avisa a la app con callbacks |
| `componente_calificacion.py` | Widget de estrellas `Calificacion`: cada objeto guarda su calificación y la app calcula el promedio |

---

## Retos

1. **Favorito:** en `tarjeta_producto.py`, agrega un `IconButton` con un corazón que cambie entre `ft.Icons.FAVORITE_BORDER` y `ft.Icons.FAVORITE` al tocarlo. El estado debe vivir en el objeto (`self.favorito`).
2. **Carrito con total:** agrega a `TarjetaProducto` un callback `al_cambiar_carrito` y muestra arriba de la tienda cuántos productos hay en el carrito y el valor total.
3. **Calificación de solo lectura:** agrega a `Calificacion` un atributo `solo_lectura: bool = False`. Cuando sea `True`, las estrellas no deben responder al toque.
