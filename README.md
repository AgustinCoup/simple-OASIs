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

Las consultas en vivo pueden dar otros ejemplos. Las respuestas del estudio están en `docs/casos/salidas/` y la verificación en Java está documentada en `docs/casos/casos_de_estudio.md`.

## Probar clamp (opcional)

Ejemplo corto en Python. En el ensayo, `clamp(0, 5, 10)` devolvió 5 y la aserción `result > lo` rechazó ese resultado correcto.

```bash
mkdir -p resultados-defensa &&
.venv/bin/python -m oasis examples/clamp.py 'result > lo' | tee resultados-defensa/clamp.txt
```
resultado en: `resultados-defensa/clamp.txt`
