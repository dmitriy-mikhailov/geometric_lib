# Geometric Library

Библиотека для вычисления площади и периметра геометрических фигур.

## Описание

Проект содержит функции для работы с четырьмя геометрическими фигурами:

- круг
- прямоугольник
- треугольник
- квадрат

Для каждой фигуры доступны две функции: `area()` для вычисления площади и `perimeter()` для вычисления периметра.

## Функции

### Круг `circle.py` 

Функция `area(r)` вычисляет площадь круга:

``` python
import math

def area(r):
    return math.pi * r * r
```

Функция `perimeter(r)` вычисляет длину окружности:

``` python
def perimeter(r):
    return 2 * math.pi * r
```

Пример:

``` python
from circle import area, perimeter

print(area(5))
print(perimeter(5))
```

### Прямоугольник `rectangle.py`

Функция `area(a, b)` вычисляет площадь прямоугольника:

``` python
def area(a, b):
    return a * b
```

Функция `perimeter(a, b)` вычисляет периметр:

``` python
def perimeter(a, b):
    return (a + b) * 2
```

Пример:

``` python
from rectangle import area, perimeter

print(area(4, 6))
print(perimeter(4, 6))
```

### Треугольник `triangle.py`

Функция `area(a, h)` вычисляет площадь треугольника по основанию и
высоте:

``` python
def area(a, h):
    return a * h / 2
```

Функция `perimeter(a, b, c)` вычисляет периметр треугольника:

``` python
def perimeter(a, b, c):
    return a + b + c
```

Пример:

``` python
from triangle import area, perimeter

print(area(6, 4))
print(perimeter(3, 4, 5))
```

### Квадрат `square.py`

Функция `area(a)` вычисляет площадь квадрата:

``` python
def area(a):
    return a * a
```

Функция `perimeter(a)` вычисляет периметр квадрата:

``` python
def perimeter(a):
    return 4 * a
```

Пример:

``` python
from square import area, perimeter

print(area(5))
print(perimeter(5))
```

# Math Formulas

## Area

- **Circle:** S = πr²
- **Rectangle:** S = ab
- **Triangle:** S = ah / 2
- **Square:** S = a²

## Perimeter

- **Circle:** P = 2πr
- **Rectangle:** P = 2(a + b)
- **Triangle:** P = a + b + c
- **Square:** P = 4a

# История изменений
- `46bb39e` - добавлен workflow GitHub Actions для запуска unit-тестов.
- `5d25400` - добавлены unit-тесты и план тестирования.
- `437c22b` - исправлен второй Python-скрипт.
- `368a1ea` - добавлен второй Python-скрипт.
- `dd8e4a0` - добавлен Python-скрипт.


