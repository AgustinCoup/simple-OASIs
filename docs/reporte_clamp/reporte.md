# Refinamiento de una aserción para `clamp` con simple-OASIs

```python
def clamp(x, lo, hi):
    """Limita x al intervalo [lo, hi] (se asume lo <= hi)."""
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x
```

## Paso 0

Aserción:

```python
assert True
```

**Test (aserción demasiado fuerte):** NINGUNO

**Mutante (aserción demasiado débil):**

```python
def clamp(x, lo, hi):
    """Limita x al intervalo [lo, hi] (se asume lo <= hi)."""
    if x < lo:
        return hi  # Mutado: devuelve hi en lugar de lo
    if x > hi:
        return hi
    return x
```

## Paso 1

Aserción:

```python
if x < lo:
    assert result == lo
```

**Test (aserción demasiado fuerte):** NINGUNO

**Mutante (aserción demasiado débil):**

```python
def clamp(x, lo, hi):
    """Clamps x to the interval [lo, hi] (assumes lo <= hi)."""
    if x < lo:
        return lo
    if x > hi:
        return lo
    return x
```

## Paso 2

Aserción:

```python
if x < lo:
    assert result == lo
if x > hi:
    assert result == hi
```

**Test (aserción demasiado fuerte):** NINGUNO

**Mutante (aserción demasiado débil):**

```python
def clamp(x, lo, hi):
    """Clamp x to the interval [lo, hi] (assumes lo <= hi)."""
    if x < lo:
        return lo
    if x > hi:
        return hi
    return lo
```

## Paso 3

Aserción:

```python
if x < lo:
    assert result == lo
if x > hi:
    assert result == hi
if lo <= x <= hi:
    assert result == x
```

**Test (aserción demasiado fuerte):** NINGUNO

**Mutante (aserción demasiado débil):** NINGUNO
