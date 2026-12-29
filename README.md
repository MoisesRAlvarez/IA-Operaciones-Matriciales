# Buscador semántico con NumPy

Este ejemplo muestra cómo ordenar cuatro documentos por su afinidad con una consulta. NumPy calcula las cuatro puntuaciones en una sola multiplicación matricial. Los vectores y el vocabulario están definidos a mano para que puedas reproducir cada cálculo.

## Instalación

Necesitas Python 3.10 o posterior y NumPy. Para crear un entorno virtual en Linux o macOS, ejecuta los siguientes comandos.

```bash
git clone https://github.com/MoisesRAlvarez/IA-Operaciones-Matriciales.git
cd IA-Operaciones-Matriciales
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy
```

## Ejemplo de uso

Sin argumentos, el programa ejecuta la consulta de ejemplo.

```bash
python buscador_semantico.py
```

Salida obtenida con Python 3.10.12 y NumPy 2.2.6.

```text
Consulta: Quiero aprender a programar IA
1. 0.7700  Implementación de agentes autónomos y automatización
2. 0.7100  Uso de Python y Docker para flujos de trabajo
3. 0.2000  Las mejores fragancias de diseñador con notas cítricas
4. 0.1200  Proyección y longevidad en perfumes de lujo
```

Para probar otra consulta, escribe el texto después del nombre del programa.

```bash
python buscador_semantico.py "Python y Docker"
python buscador_semantico.py "Perfumes de lujo"
```

## Cómo se representa una consulta

Cada vector tiene tres componentes que representan tecnología, perfumería y aspectos prácticos, como las herramientas de trabajo o la duración de una fragancia. Los pesos son ilustrativos.

El buscador compara palabras completas, sin distinguir mayúsculas ni tildes. Cada grupo de palabras activa su perfil una sola vez. Si se activan varios perfiles, el vector de consulta es su media aritmética.

| Palabras reconocidas | Vector del perfil |
| --- | --- |
| IA, programar, agentes, automatización, inteligencia | (0.9, 0.1, 0.2) |
| Python, Docker, flujos, herramientas | (0.5, 0.0, 0.9) |
| perfume, perfumes, fragancia, fragancias, cítricas | (0.0, 0.9, 0.1) |
| longevidad, proyección, duración, lujo | (0.0, 0.4, 0.9) |

El vocabulario limita el alcance de la búsqueda. Las palabras desconocidas se ignoran. Si ninguna palabra activa un perfil, el programa muestra un error y termina con el código 2.

## Cálculo de la relevancia

Cada fila de la matriz $D$ representa un documento. En la consulta de ejemplo, «programar» e «IA» activan el mismo perfil. El producto de $D$ por el vector $q$ da la puntuación de cada documento en el orden original.

$$
s = Dq =
\begin{bmatrix}
0.8 & 0.1 & 0.2 \\
0.1 & 0.9 & 0.1 \\
0.7 & 0.2 & 0.3 \\
0.0 & 0.8 & 0.2
\end{bmatrix}
\begin{bmatrix}0.9 \\ 0.1 \\ 0.2\end{bmatrix}
=
\begin{bmatrix}0.77 \\ 0.20 \\ 0.71 \\ 0.12\end{bmatrix}
$$

Por ejemplo, el documento sobre agentes autónomos obtiene la puntuación más alta con $0.8(0.9) + 0.1(0.1) + 0.2(0.2) = 0.77$.

En NumPy, `MATRIZ @ vectorizar(consulta)` combina una matriz de forma `(4, 3)` con un vector de forma `(3,)` y devuelve un vector de forma `(4,)`. El producto punto depende de la magnitud de los vectores y puede superar 1. El buscador ordena las puntuaciones de mayor a menor y conserva el orden original en caso de empate.

## Pruebas

```bash
python -m unittest -v
```

Las pruebas verifican las puntuaciones y el orden del ejemplo, las consultas por tema, la combinación de perfiles y el manejo de consultas vacías o desconocidas.