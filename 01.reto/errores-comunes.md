# Errores comunes del reto integrador

Una página para tener al lado. Lee siempre la **última línea** del
mensaje: casi siempre dice el archivo y el número de línea.

| Mensaje | Qué significa | Qué hacer |
|---|---|---|
| `NotImplementedError: TODO 2.3: implementa cargar_pedidos()` | Es el esqueleto avisando del siguiente hueco | Rellena ese TODO. No es un error real |
| `SyntaxError: expected ':'` | Falta un dos puntos en un `if`, `for`, `def` o `class` | Mira la línea anterior a la que marca el error |
| `IndentationError: unexpected indent` | Hay espacios de más o de menos | Usa siempre 4 espacios; no mezcles tabuladores |
| `NameError: name 'pedido' is not defined` | El nombre no existe, está mal escrito o se usa antes de crearse | Revisa la ortografía y el orden de las líneas |
| `AttributeError: 'NoneType' object has no attribute 'append'` | Una función devolvió `None` porque no tiene `return` | Añade `return` a la función que construye la lista |
| `TypeError: __init__() missing 1 required positional argument` | Se instancia una clase sin pasar todos los argumentos | Cuenta los parámetros de `__init__` y pásalos todos |
| `AttributeError: 'Pedido' object has no attribute 'linea'` | Atributo mal escrito, o no asignado en `__init__` | Usa el mismo nombre en `__init__` y en los métodos (`lineas`) |
| `KeyError: 'lineas'` | El diccionario no tiene esa clave | Compara tu JSON con `datos/pedidos_ejemplo.json` |
| `FileNotFoundError: [Errno 2] No such file or directory` | Falta la carpeta `datos/` o la ruta es distinta | Ejecuta desde `reto/`; `main()` crea la carpeta, la prueba del hito 2 no |
| `ModuleNotFoundError: No module named 'gestor_pedidos'` | No has copiado el esqueleto, o ejecutas desde otra carpeta | Copia `gestor_pedidos_esqueleto.py` a `gestor_pedidos.py` en `reto/` |
| `ValueError: could not convert string to float: 'abc'` | Se convierte sin validar antes | Llama a `precio_valido()` antes de `float()` |
| `UnboundLocalError: local variable ... referenced before assignment` | Se asigna dentro de una función a un nombre que se lee antes | Pásalo como parámetro; el programa no necesita `global` |
| El JSON sale en una sola línea | Falta `indent=2` | `json.dump(datos, f, indent=2, ensure_ascii=False)` |
| Los acentos salen como `\u00f1` | Falta `ensure_ascii=False` | Añádelo a `json.dump` |
| El CSV tiene una línea en blanco entre filas | Falta `newline=''` | `open(ruta, 'w', newline='', encoding='utf-8')` |
| El programa no guarda al salir | La opción 5 no llama a las funciones | Dentro de `elif opcion == '5'` guarda JSON y CSV antes de `break` |

## Cómo leer un traceback

```text
Traceback (most recent call last):
  File "gestor_pedidos.py", line 87, in <module>
    main()
  File "gestor_pedidos.py", line 71, in main
    total_facturado(pedidos)
  File "gestor_pedidos.py", line 52, in total_facturado
    total = total + pedido.total()
TypeError: unsupported operand type(s) for +: 'float' and 'NoneType'
```

Se lee **de abajo arriba**:

1. `TypeError: ... 'float' and 'NoneType'` → alguien devolvió `None`.
2. `line 52, in total_facturado` → el fallo está en esa línea.
3. `pedido.total()` → la función `total()` no tiene `return` o devuelve
   `None`.

Las líneas de arriba solo cuentan por dónde pasó el programa hasta
llegar ahí.
