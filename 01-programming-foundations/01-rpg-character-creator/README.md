# 01. RPG Character Creator

Generador y validador de fichas de personaje para juegos de rol en consola.

### Requerimientos y validaciones implementadas
* **Nombre del personaje:** Debe ser una cadena de texto (`str`) no vacía, sin espacios y con un máximo de 10 caracteres.
* **Atributos (`STR`, `INT`, `CHA`):** Deben ser números enteros (excluyendo booleanos), con un valor mínimo de `1`, máximo de `4` y una suma total exacta de `7` puntos iniciales.
* **Salida visual:** Renderiza barras de progreso de 10 posiciones utilizando caracteres Unicode (`●` y `○`).

### Ejecución
```bash
python main.py
