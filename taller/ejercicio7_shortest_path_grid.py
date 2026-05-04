"""
Ejercicio 7 - Programación Dinámica
Shortest Path in Grid: costo mínimo desde (0,0) hasta (m-1, n-1)
moviéndose solo hacia la derecha (→), hacia abajo (↓) o en diagonal (↘).

Relación de recurrencia:
  dp[i][j] = grid[i][j] + min(
      dp[i-1][j],    # viene de arriba
      dp[i][j-1],    # viene de la izquierda
      dp[i-1][j-1]   # viene de la diagonal superior-izquierda
  )
  Caso base: dp[0][0] = grid[0][0]

Optimización de espacio a O(n):
  En lugar de mantener toda la tabla dp (O(m×n)), solo necesitamos
  la fila anterior y la fila actual. Esto reduce el espacio a O(n).
  Adicionalmente, con un solo arreglo 1D y procesamiento cuidadoso
  podemos mantenerlo en O(n).
"""


def shortest_path_grid_on(grid: list[list[int]]) -> tuple[int, list[list[int]]]:
    """
    Calcula el costo mínimo de (0,0) a (m-1, n-1) con espacio O(n).

    Movimientos permitidos: derecha (→), abajo (↓), diagonal (↘).

    Retorna (costo_minimo, tabla_dp_completa_para_visualización).
    """
    m = len(grid)
    n = len(grid[0])

    # ── Inicialización con la primera fila ────────────────────────────────────
    # dp[j] representa el costo mínimo para llegar a la celda (fila_actual, j)
    dp = [0] * n
    dp[0] = grid[0][0]
    for j in range(1, n):
        # Primera fila: solo se puede llegar desde la izquierda
        dp[j] = dp[j - 1] + grid[0][j]

    # Guardamos la tabla completa solo para visualización (no afecta la lógica O(n))
    tabla_viz = [dp[:]]

    # ── Procesamiento fila por fila ───────────────────────────────────────────
    for i in range(1, m):
        nueva_dp = [0] * n

        # Primera columna: solo se puede llegar desde arriba
        nueva_dp[0] = dp[0] + grid[i][0]

        for j in range(1, n):
            # Tres posibles orígenes:
            desde_arriba    = dp[j]          # dp anterior en misma columna
            desde_izquierda = nueva_dp[j - 1]  # ya calculado en esta fila
            desde_diagonal  = dp[j - 1]      # dp anterior en columna j-1

            nueva_dp[j] = grid[i][j] + min(desde_arriba, desde_izquierda, desde_diagonal)

        dp = nueva_dp
        tabla_viz.append(dp[:])

    return dp[n - 1], tabla_viz


def reconstruir_camino(grid: list[list[int]], tabla: list[list[int]]) -> list[tuple]:
    """
    Reconstruye el camino óptimo desde (m-1,n-1) hasta (0,0) hacia atrás.
    """
    m, n = len(grid), len(grid[0])
    camino = [(m - 1, n - 1)]
    i, j = m - 1, n - 1

    while i > 0 or j > 0:
        opciones = []
        if i > 0:
            opciones.append((tabla[i - 1][j], i - 1, j))       # arriba
        if j > 0:
            opciones.append((tabla[i][j - 1], i, j - 1))       # izquierda
        if i > 0 and j > 0:
            opciones.append((tabla[i - 1][j - 1], i - 1, j - 1))  # diagonal

        _, i, j = min(opciones)
        camino.append((i, j))

    camino.reverse()
    return camino


def imprimir_grid(grid: list[list[int]], titulo: str = "Grid") -> None:
    print(f"\n{titulo}:")
    for fila in grid:
        print("  " + "  ".join(f"{v:3}" for v in fila))


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Ejemplo 1: grid 3×3
    grid1 = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1],
    ]
    costo1, tabla1 = shortest_path_grid_on(grid1)
    camino1 = reconstruir_camino(grid1, tabla1)
    imprimir_grid(grid1, "Grid 3×3")
    imprimir_grid(tabla1, "Tabla DP")
    # Con movimiento diagonal permitido, el camino óptimo es (0,0)→(1,0)→(2,1)→(2,2)
    # con costo 1+1+2+1 = 5. El valor 7 corresponde al problema SIN diagonal.
    print(f"  Costo mínimo: {costo1}  (con diagonal: 5 | sin diagonal sería: 7)")
    print(f"  Camino: {camino1}")

    print()

    # Ejemplo 2: grid 4×4
    grid2 = [
        [1, 2, 3, 4],
        [2, 2, 1, 3],
        [3, 1, 2, 1],
        [4, 3, 1, 1],
    ]
    costo2, tabla2 = shortest_path_grid_on(grid2)
    camino2 = reconstruir_camino(grid2, tabla2)
    imprimir_grid(grid2, "Grid 4×4")
    imprimir_grid(tabla2, "Tabla DP")
    print(f"  Costo mínimo: {costo2}")
    print(f"  Camino: {camino2}")

    print("""
RELACIÓN DE RECURRENCIA:
  dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])

  Significado: el costo mínimo para llegar a (i,j) es el valor de la
  celda más el mínimo entre llegar desde arriba, desde la izquierda
  o desde la diagonal.

OPTIMIZACIÓN DE ESPACIO O(n):
  Solo necesitamos la fila anterior (dp) y la fila actual (nueva_dp).
  Esto reduce el espacio de O(m×n) a O(n), donde n es el número de columnas.
  La tabla completa se guarda solo para visualización/reconstrucción del camino.
""")
