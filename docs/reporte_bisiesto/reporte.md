# Refinamiento de una aserción para `es_bisiesto` con simple-OASIs

```python
def es_bisiesto(año):
    """Divisible por 4, salvo los divisibles por 100 que no lo sean por 400."""
    return año % 4 == 0 and (año % 100 != 0 or año % 400 == 0)
```

## Paso 0

Aserción:

```python
assert True
```

**Test (aserción demasiado fuerte):** NINGUNO

**Mutante (aserción demasiado débil):**

```python
def es_bisiesto(año):
    """Divisible por 4, salvo los divisibles por 100 que no lo sean por 400."""
    return año % 4 == 0 and (año % 100 != 0 and año % 400 == 0)
```

## Paso 1

Aserción:

```python
if año % 4 == 0:
    assert result == True
```

**Test (aserción demasiado fuerte):**

```python
def es_bisiesto(año):
    """Divisible por 4, salvo los divisibles por 100 que no lo sean por 400."""
    return año % 4 == 0 and (año % 100 != 0 or año % 400 == 0)

def test_assertion_fails():
    año = 1900
    result = es_bisiesto(año)
    if año % 4 == 0:
        assert result == True
```

**Mutante (aserción demasiado débil):**

```python
def es_bisiesto(año):
    """Divisible por 4, salvo los divisibles por 100 que no lo sean por 400."""
    return año % 4 == 0
```

## Paso 2

Aserción:

```python
if año % 4 == 0 and año % 100 != 0:
    assert result == True
```

**Test (aserción demasiado fuerte):** NINGUNO

**Mutante (aserción demasiado débil):**

```python
def es_bisiesto(año):
    """Divisible por 4, salvo los divisibles por 100 que no lo sean por 400."""
    return año % 4 == 0
```

## Paso 3

Aserción:

```python
if año % 4 == 0 and año % 100 != 0:
    assert result == True
if año % 100 == 0 and año % 400 != 0:
    assert result == False
```

**Test (aserción demasiado fuerte):** NINGUNO

**Mutante (aserción demasiado débil):**

```python
def es_bisiesto(año):
    return año % 100 != 0 or año % 400 == 0
```

## Paso 4

Aserción:

```python
if año % 4 == 0 and año % 100 != 0:
    assert result == True
if año % 100 == 0 and año % 400 != 0:
    assert result == False
if año % 4 != 0:
    assert result == False
```

**Test (aserción demasiado fuerte):** NINGUNO

**Mutante (aserción demasiado débil):**

```python
def es_bisiesto(año):
    """Divisible por 4, salvo los divisibles por 100 que no lo sean por 400."""
    return año % 4 == 0 and año % 100 != 0
```

## Paso 5

Aserción:

```python
if año % 4 == 0 and año % 100 != 0:
    assert result == True
if año % 100 == 0 and año % 400 != 0:
    assert result == False
if año % 4 != 0:
    assert result == False
if año % 400 == 0:
    assert result == True
```

**Test (aserción demasiado fuerte):** NINGUNO

**Mutante (aserción demasiado débil):**

```python
def es_bisiesto(año):
    """Divisible por 4, salvo los divisibles por 100 que no lo sean por 400."""
    return int(año % 4 == 0 and (año % 100 != 0 or año % 400 == 0))
```

## Paso 6

Aserción:

```python
if año % 4 == 0 and año % 100 != 0:
    assert result == True
if año % 100 == 0 and año % 400 != 0:
    assert result == False
if año % 4 != 0:
    assert result == False
if año % 400 == 0:
    assert result == True
assert type(result) == bool
```

**Test (aserción demasiado fuerte):** NINGUNO

**Mutante (aserción demasiado débil):** NINGUNO
