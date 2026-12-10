# simple-OASIs

## Preparar la terminal

Antes de la defensa, abrí Bash en el proyecto. Podés repetir las pruebas sin borrar nada. Cada corrida reemplaza su archivo en `resultados-defensa/`.

```bash
cd ~/0_Workspace/seminario_cs_comp/Practica/simple-OASIs/simple-OASIs && set -o pipefail
```
resultado en: `~/0_Workspace/seminario_cs_comp/Practica/simple-OASIs/simple-OASIs/`

Prepará el entorno si es la primera vez en esta máquina.

```bash
python3 -m venv .venv && .venv/bin/python -m pip install -r requirements.txt
```
resultado en: `.venv/`

Dejá cargada la clave antes de empezar. Pegala desde tu archivo cuando Bash la pida y mantené abierta esa terminal.

```bash
read -rsp 'Clave de OpenRouter: ' OPENROUTER_API_KEY; printf '\n'; export OPENROUTER_API_KEY
```
resultado en: `OPENROUTER_API_KEY` (variable de esta terminal)

## Correr las pruebas

### Probar la herramienta sin conexión

```bash
mkdir -p resultados-defensa &&
.venv/bin/python -m unittest discover -s tests -t . -v 2>&1 | tee resultados-defensa/tests.txt
```
resultado en: `resultados-defensa/tests.txt`

En el ensayo pasaron las cuatro pruebas. Los mensajes de argumentos inválidos son parte del test de la línea de comandos. Al final debe aparecer `OK`.

### Analizar la fusión de dos fichas

```bash
mkdir -p resultados-defensa &&
.venv/bin/python -m oasis docs/casos/Cell.java \
    'Postcondicion de Cell.mergeWith(Cell other), contrato inferido por Daikon: result != null && this.value == other.value && (this.value == 2 || this.value == 4) && (result.value == 4 || result.value == 8) && this.value < result.value' | tee resultados-defensa/mergeWith.txt
```
resultado en: `resultados-defensa/mergeWith.txt`

En el estudio, simple-OASIs propuso fusionar dos fichas de 8. JUnit confirmó que devuelven 16 y que el contrato de Daikon rechaza esa jugada válida. El equipo cambió la condición para exigir el doble del valor de entrada.

### Analizar la lectura del puntaje

```bash
mkdir -p resultados-defensa &&
.venv/bin/python -m oasis docs/casos/Board.java \
    'Postcondicion de Board.getScore(): result == this.score && result >= 0' | tee resultados-defensa/getScore.txt
```
resultado en: `resultados-defensa/getScore.txt`

El modelo propuso `return ++this.score`. En la prueba con un tablero nuevo, el puntaje pasó de 0 a 1 al leerlo. La aserción aceptó el 1. Al exigir que el puntaje conserve su valor anterior, la prueba detectó el mutante.

### Analizar las posiciones vacías

```bash
mkdir -p resultados-defensa &&
.venv/bin/python -m oasis docs/casos/Board.java \
    'Postcondicion de Board.getEmptyPositions(), contrato inferido por Daikon: result != null && result.getClass() == java.util.HashSet.class' | tee resultados-defensa/getEmptyPositions.txt
```
resultado en: `resultados-defensa/getEmptyPositions.txt`

El modelo propuso intercambiar fila y columna. En la prueba con el tablero `0,2;0,0`, el mutante devolvió (0,1) en lugar de (1,0). El resultado seguía siendo un HashSet. Comparar sus posiciones con las casillas vacías permitió detectar el error.

## Leer los resultados guardados

Los diez archivos de `docs/casos/salidas/` son respuestas de simple-OASIs guardadas durante el estudio. Para cada método se analizó el mismo código Java con dos aserciones: primero con el contrato inferido por Daikon y traducido por el equipo (`original`), después con el contrato revisado por el equipo (`refinada`). Cada análisis incluye las dos consultas de la herramienta.

Leé primero la línea `Aserción`: es lo que recibió el modelo. En `FUERTE` buscá un resultado correcto que la aserción rechace. En `DÉBIL` buscá un cambio de código que la aserción deje pasar. Las sugerencias que aparecen más abajo son parte de la respuesta.

Cada comando abre la original y la refinada, en ese orden. En `less`, escribí `:n` y presioná Enter para pasar al segundo archivo. Salí con `q`.

### Leer las fusiones de fichas

```bash
less docs/casos/salidas/caso1_cell_mergeWith_{original,refinada}.txt
```
resultado en: terminal (lectura de los dos archivos)

**Original.** El contrato rechaza una fusión válida de 8 + 8 y acepta un mutante que multiplica una ficha de 2 por cuatro. **Refinada.** Exige el doble del valor de entrada. En esta corrida el modelo no encontró un mutante que cambiara el valor devuelto y pasara esa condición.

### Leer las consultas de puntaje

```bash
less docs/casos/salidas/caso2_board_getScore_{original,refinada}.txt
```
resultado en: terminal (lectura de los dos archivos)

**Original.** Exige que el puntaje sea menor que 2048, incluso cuando una jugada válida alcanza ese puntaje. **Refinada.** El equipo quitó ese tope. Al analizarla, el modelo propuso `return ++this.score`: cambia el puntaje al leerlo y aun así pasa la comparación. Exigir que el puntaje conserve su valor anterior fue la conclusión posterior del equipo.

### Leer las consultas de posiciones vacías

```bash
less docs/casos/salidas/caso3_board_getEmptyPositions_{original,refinada}.txt
```
resultado en: terminal (lectura de los dos archivos)

**Original.** Con devolver un HashSet alcanza para pasar la aserción, aunque contenga casillas ocupadas. **Refinada.** Exige exactamente las posiciones vacías. El modelo propone, entre otros cambios, devolver un LinkedHashSet con las mismas posiciones.

### Distinguir las otras salidas

| Ruta | De dónde sale |
|---|---|
| `docs/casos/salidas/*_prompt_v1.txt` | Cuatro respuestas anteriores: original y refinada de puntaje y de posiciones vacías. Se usaron instrucciones anteriores para el modelo. Por ejemplo, propuso cambiar `move()` al analizar el puntaje. Los seis archivos de arriba usan las instrucciones revisadas. |
| `docs/casos/verificacion/resultados_mutantes.txt` | Registro del arnés de Java. Muestra qué devolvieron el programa original y cada mutante al ejecutarlos, y qué condiciones pasaron. |
| `resultados-defensa/` | Salidas locales que guarda `tee`. Los comandos de arriba generan `mergeWith.txt` con la aserción original, `getScore.txt` con la refinada y `getEmptyPositions.txt` con la original. `tests.txt` contiene la salida de las pruebas de Python. |

## Probar clamp (opcional)

Ejemplo corto en Python. En el ensayo, `clamp(0, 5, 10)` devolvió 5 y la aserción `result > lo` rechazó ese resultado correcto.

```bash
mkdir -p resultados-defensa &&
.venv/bin/python -m oasis examples/clamp.py 'result > lo' | tee resultados-defensa/clamp.txt
```
resultado en: `resultados-defensa/clamp.txt`
