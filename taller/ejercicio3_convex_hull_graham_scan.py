"""
Ejercicio 3 - Algoritmos Voraces
Convex Hull (Envolvente Convexa) — Algoritmo Graham Scan.

El problema: dado un conjunto de puntos en el plano, encontrar el polígono
convexo más pequeño que los contiene a todos.

Algoritmo Graham Scan — O(n log n):
  1. Elegir el punto más bajo (y menor x en caso de empate) como pivote P0.
  2. Ordenar los demás puntos por ángulo polar respecto a P0.
     En caso de ángulo igual, ordenar por distancia (más cercano primero,
     excepto el último grupo donde se invierte para garantizar convexidad).
  3. Recorrer los puntos ordenados manteniendo una pila:
     - Si el giro formado por los dos últimos puntos de la pila y el punto
       actual es un giro a la izquierda (o recto), se agrega.
     - Si es un giro a la derecha (no convexo), se saca el tope de la pila.

Aplicaciones reales de la envolvente convexa:
  1. Detección de colisiones en videojuegos y simulaciones físicas:
     se usa la envolvente convexa de un objeto 3D/2D como aproximación
     simplificada para pruebas rápidas de intersección (GJK algorithm).
  2. Reconocimiento de formas y visión por computadora:
     para describir la silueta de objetos detectados en imágenes,
     calcular defectos de convexidad (útil en reconocimiento de gestos
     con la mano) y medir la "convexidad" de una región.
"""

import math
from typing import NamedTuple


class Point(NamedTuple):
    x: float
    y: float


def cross_product(O: Point, A: Point, B: Point) -> float:
    """
    Producto vectorial de los vectores OA y OB.
    > 0 → giro a la izquierda (sentido antihorario)
    = 0 → colineales
    < 0 → giro a la derecha (sentido horario) → no convexo
    """
    return (A.x - O.x) * (B.y - O.y) - (A.y - O.y) * (B.x - O.x)


def distance_sq(A: Point, B: Point) -> float:
    """Distancia al cuadrado entre dos puntos (evita sqrt innecesario)."""
    return (A.x - B.x) ** 2 + (A.y - B.y) ** 2


def graham_scan(points: list[Point]) -> list[Point]:
    """
    Calcula la envolvente convexa de un conjunto de puntos usando Graham Scan.

    Retorna los vértices del casco convexo en orden antihorario.
    Requiere al menos 3 puntos no colineales.
    """
    n = len(points)
    if n < 3:
        return list(points)  # Con < 3 puntos el casco es trivial

    # ── Paso 1: pivote = punto más bajo (menor y, desempate por menor x) ──────
    pivot = min(points, key=lambda p: (p.y, p.x))

    # ── Paso 2: ordenar por ángulo polar respecto al pivote ───────────────────
    def sort_key(p: Point):
        if p == pivot:
            return (-math.inf, 0)
        angle = math.atan2(p.y - pivot.y, p.x - pivot.x)
        dist  = distance_sq(pivot, p)
        return (angle, dist)

    sorted_pts = sorted(points, key=sort_key)

    # Eliminar puntos colineales intermedios (conservar solo el más lejano
    # en cada dirección angular) para manejar casos degenerados
    # Nota: la implementación estándar los maneja en el paso de la pila.

    # ── Paso 3: construcción del casco con pila ───────────────────────────────
    hull = []
    for p in sorted_pts:
        # Mientras el giro no sea estrictamente a la izquierda, desapilar
        while len(hull) >= 2 and cross_product(hull[-2], hull[-1], p) <= 0:
            hull.pop()
        hull.append(p)

    return hull


# ── Visualización simple en consola ───────────────────────────────────────────
def print_hull(points: list[Point], hull: list[Point]) -> None:
    print(f"Puntos de entrada ({len(points)}): {points}")
    print(f"Envolvente convexa ({len(hull)} vértices):")
    for i, p in enumerate(hull):
        print(f"  [{i}] {p}")


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Ejemplo 1: cuadrado con punto interior
    puntos1 = [
        Point(0, 0), Point(4, 0), Point(4, 4), Point(0, 4),
        Point(2, 2),  # punto interior — no debe aparecer en el casco
    ]
    hull1 = graham_scan(puntos1)
    print("=== Ejemplo 1: cuadrado con punto interior ===")
    print_hull(puntos1, hull1)

    print()

    # Ejemplo 2: nube de puntos arbitraria
    puntos2 = [
        Point(1, 1), Point(2, 5), Point(3, 3), Point(5, 3),
        Point(3, 2), Point(2, 2), Point(4, 6), Point(6, 2),
    ]
    hull2 = graham_scan(puntos2)
    print("=== Ejemplo 2: nube de puntos ===")
    print_hull(puntos2, hull2)

    print()

    # Ejemplo 3: puntos colineales
    puntos3 = [Point(0, 0), Point(1, 1), Point(2, 2), Point(3, 3),
               Point(0, 3), Point(3, 0)]
    hull3 = graham_scan(puntos3)
    print("=== Ejemplo 3: puntos con colineales ===")
    print_hull(puntos3, hull3)

    print("""
Aplicaciones reales de la Envolvente Convexa:
  1. Detección de colisiones (videojuegos/física): la envolvente convexa
     aproxima la forma de un objeto para pruebas de intersección rápidas.
  2. Visión por computadora: describe siluetas de objetos, calcula defectos
     de convexidad para reconocimiento de gestos con la mano.
""")
