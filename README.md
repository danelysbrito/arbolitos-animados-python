# 🎄 Arbolitos animados con Python

### 3 arbolitos, 3 librerías, menos de 50 líneas de código cada uno

Aprende Python dibujando: cada arbolito es **un solo archivo** que puedes copiar, ejecutar y cambiar a tu gusto. 🚀

| 1. turtle | 2. matplotlib | 3. pygame |
|:---:|:---:|:---:|
| <img src="imagenes/arbolito_1_turtle.gif" width="260" alt="Arbolito que se dibuja solo y enciende sus luces"> | <img src="imagenes/arbolito_2_matplotlib.gif" width="260" alt="Arbolito 3D que gira con una espiral de luces de colores"> | <img src="imagenes/arbolito_3_pygame.gif" width="260" alt="Arbolito con luces que brillan y nieve cayendo"> |
| Se dibuja solo, trazo a trazo | Gira en 3D con una espiral de luces | Con nieve, y cada clic agrega una luz |
| ⭐ Fácil · 40 líneas | ⭐⭐ Intermedio · 37 líneas | ⭐⭐⭐ Avanzado · 47 líneas |
| [Ver código](arbolito_1_turtle.py) | [Ver código](arbolito_2_matplotlib.py) | [Ver código](arbolito_3_pygame.py) |

---

## 🚀 Cómo ejecutarlos

Necesitas [Python 3](https://www.python.org/downloads/) en tu computador, porque los arbolitos se abren en una ventana.

**Paso 1.** Descarga este repositorio: botón verde **Code → Download ZIP**, y descomprímelo.

**Paso 2.** Abre una terminal dentro de la carpeta e instala las librerías (`turtle` normalmente ya viene con Python):

```bash
pip install -r requirements.txt
```

**Paso 3.** Ejecuta el que quieras:

```bash
python arbolito_1_turtle.py
python arbolito_2_matplotlib.py
python arbolito_3_pygame.py
```

Para salir, cierra la ventana.

<details>
<summary>🌐 ¿Puedo verlo sin instalar nada?</summary>

Sí, el **arbolito 2** funciona en [Google Colab](https://colab.research.google.com/). Pega el código en una celda y cambia la última línea, `plt.show()`, por estas:

```python
from IPython.display import HTML
video = anim.to_html5_video()
plt.close()
HTML(video)
```

Puede demorar cerca de un minuto en generar la animación. Los arbolitos 1 y 3 necesitan una ventana, así que se ejecutan en tu computador.
</details>

<details>
<summary>🛠️ ¿Te sale un error?</summary>

- **`No module named 'pygame'` (o `matplotlib`):** falta instalar las librerías. Ejecuta `python -m pip install -r requirements.txt`. Si pygame no se instala, prueba con `python -m pip install pygame-ce`, que funciona con el mismo código.
- **Instalaste las librerías y sigue diciendo `No module named ...`:** probablemente tu editor usa otro Python. Ejecuta el arbolito desde la misma terminal donde instalaste, con `python arbolito_3_pygame.py`. Si usas un entorno virtual (`.venv`) en Windows, instala con `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` y ejecuta con `.\.venv\Scripts\python.exe arbolito_3_pygame.py`.
- **`python` no se reconoce:** prueba con `python3` (Mac y Linux) o `py` (Windows).
- **`pip` no se reconoce:** usa `python -m pip install -r requirements.txt`.
- **`No module named 'tkinter'` en el arbolito 1:** en Ubuntu o Debian, instala `sudo apt install python3-tk`. En Mac con Homebrew, `brew install python-tk`.
- **El arbolito 2 gira lento:** cambia los tres `4000` del código por `1500`.
</details>

---

## 🧠 Qué aprendes con cada uno

| Arbolito | Conceptos |
|---|---|
| **turtle** | Funciones, bucles `for`, listas, coordenadas y repetir una acción cada cierto tiempo |
| **matplotlib** | Arreglos de NumPy, gráficos de dispersión en 3D, mapas de color y `FuncAnimation` |
| **pygame** | El bucle principal de un juego, eventos del mouse, números al azar y mezcla de colores |

---

## 🎨 Hazlo tuyo

1. **⭐ Cambia los colores:** edita la lista `COLORES` en el arbolito 1 o en el 3.
2. **⭐ Más nieve:** en el arbolito 3, cambia `range(160)` por `range(400)`.
3. **⭐⭐ Más vueltas de luces:** en el arbolito 2, cambia el `8` de `vuelta = z * 2 * np.pi * 8`.
4. **⭐⭐⭐ Desafío:** haz que la tecla espacio cambie los colores de las luces en el arbolito 3. Pista: `pygame.KEYDOWN`.

¿Hiciste tu propia versión? Súbela a tus historias y etiquétame en [@danelys.brito](https://www.instagram.com/danelys.brito/). 💛

---

## 👩‍💻 Sobre mí

Soy **Danelys Brito**, ingeniera informática. Comparto contenido de **Inteligencia Artificial, Machine Learning y datos** explicado en simple, pensado para emprendedores.

📸 Instagram: [@danelys.brito](https://www.instagram.com/danelys.brito/)

Si te gustó, **regálale una ⭐ a este repositorio** (botón *Star* arriba a la derecha) y compártelo con alguien que quiera aprender Python.

---

<sub>Puedes usar y compartir este material libremente para aprender. Si lo compartes, menciona la fuente: [@danelys.brito](https://www.instagram.com/danelys.brito/).</sub>
