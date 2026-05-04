"""
Ejercicio 6 - Algoritmos Voraces
Red de Fibra Óptica — Árbol de Expansión Mínima (MST).

Problema: conectar N municipios con fibra óptica minimizando el costo total,
sin formar ciclos (árbol de expansión mínima).

Se implementan AMBOS algoritmos:
  • Kruskal  — O(E log E): ordena aristas y usa Union-Find para evitar ciclos.
  • Prim     — O(E log V) con heap: crece el árbol desde un nodo semilla.

Grafo de ejemplo: 6 municipios colombianos con costos estimados (millones COP).
"""

import heapq
from dataclasses import dataclass, field


# ── Estructura Union-Find (para Kruskal) ───────────────────────────────────────
class UnionFind:
    """
    Estructura de conjuntos disjuntos con compresión de caminos y unión por rango.
    Garantiza operaciones casi O(1) amortizado.
    """
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank   = [0] * n

    def find(self, x: int) -> int:
        """Encuentra la raíz con compresión de caminos."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # compresión
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """
        Une los conjuntos de x e y.
        Retorna True si se unieron (estaban en conjuntos distintos),
        False si ya estaban en el mismo conjunto (formarían ciclo).
        """
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False  # mismo componente → ciclo
        # Unión por rango: el árbol más bajo se cuelga del más alto
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


@dataclass(order=True)
class Arista:
    costo: int
    u: int = field(compare=False)
    v: int = field(compare=False)


def kruskal(n: int, aristas: list[Arista]) -> tuple[list[Arista], int]:
    """
    Algoritmo de Kruskal para MST.

    Parámetros:
        n       : número de nodos (municipios)
        aristas : lista de Arista(costo, u, v)

    Retorna (aristas_mst, costo_total).
    """
    # Ordenar aristas por costo ascendente
    aristas_ord = sorted(aristas)
    uf  = UnionFind(n)
    mst = []
    costo_total = 0

    for arista in aristas_ord:
        # Solo agregar si no forma ciclo
        if uf.union(arista.u, arista.v):
            mst.append(arista)
            costo_total += arista.costo
            if len(mst) == n - 1:
                break  # MST completo con n-1 aristas

    return mst, costo_total


def prim(n: int, adj: list[list[tuple[int, int]]]) -> tuple[list[tuple], int]:
    """
    Algoritmo de Prim para MST usando min-heap.

    Parámetros:
        n   : número de nodos
        adj : lista de adyacencia adj[u] = [(costo, v), ...]

    Retorna (aristas_mst, costo_total) donde aristas_mst = [(u, v, costo), ...].
    """
    visitado    = [False] * n
    heap        = [(0, 0, -1)]  # (costo, nodo_actual, nodo_padre)
    mst         = []
    costo_total = 0

    while heap and len(mst) < n:
        costo, u, padre = heapq.heappop(heap)

        if visitado[u]:
            continue

        visitado[u] = True
        costo_total += costo

        if padre != -1:
            mst.append((padre, u, costo))

        # Agregar vecinos no visitados al heap
        for peso, v in adj[u]:
            if not visitado[v]:
                heapq.heappush(heap, (peso, v, u))

    return mst, costo_total


def imprimir_mst(nombre: str, municipios: list[str],
                 aristas_mst: list, costo_total: int) -> None:
    print(f"\n{'─'*55}")
    print(f"Algoritmo: {nombre}")
    print(f"  Costo total MST: ${costo_total:,} millones COP")
    print("  Conexiones:")
    for arista in aristas_mst:
        if isinstance(arista, Arista):
            u, v, c = arista.u, arista.v, arista.costo
        else:
            u, v, c = arista
        print(f"    {municipios[u]:>12} ↔ {municipios[v]:<12}  ${c:,}M")


# ── Datos del problema ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    municipios = [
        "Bogotá",       # 0
        "Medellín",     # 1
        "Cali",         # 2
        "Barranquilla", # 3
        "Bucaramanga",  # 4
        "Manizales",    # 5
    ]
    N = len(municipios)

    # Costos estimados en millones de COP (grafo no dirigido)
    # Formato: (costo, municipio_i, municipio_j)
    datos_aristas = [
        (400, 0, 1),  # Bogotá - Medellín
        (500, 0, 2),  # Bogotá - Cali
        (700, 0, 3),  # Bogotá - Barranquilla
        (300, 0, 4),  # Bogotá - Bucaramanga
        (350, 0, 5),  # Bogotá - Manizales
        (250, 1, 2),  # Medellín - Cali
        (600, 1, 3),  # Medellín - Barranquilla
        (450, 1, 4),  # Medellín - Bucaramanga
        (150, 1, 5),  # Medellín - Manizales
        (550, 2, 3),  # Cali - Barranquilla
        (800, 2, 4),  # Cali - Bucaramanga
        (200, 2, 5),  # Cali - Manizales
        (500, 3, 4),  # Barranquilla - Bucaramanga
        (650, 3, 5),  # Barranquilla - Manizales
        (350, 4, 5),  # Bucaramanga - Manizales
    ]

    # ── Kruskal ────────────────────────────────────────────────────────────────
    aristas = [Arista(c, u, v) for c, u, v in datos_aristas]
    mst_k, costo_k = kruskal(N, aristas)
    imprimir_mst("Kruskal", municipios, mst_k, costo_k)

    # ── Prim ───────────────────────────────────────────────────────────────────
    # Construir lista de adyacencia
    adj: list[list[tuple[int, int]]] = [[] for _ in range(N)]
    for c, u, v in datos_aristas:
        adj[u].append((c, v))
        adj[v].append((c, u))

    mst_p, costo_p = prim(N, adj)
    imprimir_mst("Prim", municipios, mst_p, costo_p)

    # Verificación: ambos algoritmos deben producir el mismo costo total
    assert costo_k == costo_p, "¡Los costos de Kruskal y Prim difieren!"
    print(f"\n✓ Ambos algoritmos coinciden en el costo mínimo: ${costo_k:,}M COP")

    print("""
NOTAS:
  • Kruskal es preferible cuando el grafo es disperso (pocas aristas).
  • Prim con heap es preferible en grafos densos.
  • Ambos garantizan el MST óptimo (árbol de expansión mínima).
  • El MST asegura que todos los municipios queden conectados sin ciclos
    y con el menor costo total de tendido de fibra óptica.
""")
