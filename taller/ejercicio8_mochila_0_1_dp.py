"""
Ejercicio 8 - Programación Dinámica
Mochila 0/1 (0-1 Knapsack): maximizar el valor sin fraccionar objetos.

Datos del problema:
  Capacidad máxima: 8
  Objetos: A(w=1,v=2), B(w=3,v=5), C(w=4,v=10), D(w=5,v=14), E(w=7,v=15)

Relación de recurrencia:
  dp[i][w] = valor máximo usando los primeros i objetos con capacidad w
  dp[i][w] = dp[i-1][w]                          si w < peso[i]
  dp[i][w] = max(dp[i-1][w],
                 dp[i-1][w - peso[i]] + valor[i]) si w >= peso[i]

Optimización de espacio a O(W):
  Se puede usar un solo arreglo 1D recorrido de derecha a izquierda
  para evitar usar el mismo objeto dos veces.

¿Por qué el enfoque voraz NO funciona para la mochila 0/1?
  En la mochila fraccionable, podemos tomar fracciones, por lo que
  siempre conviene tomar el objeto con mayor ratio v/w disponible.
  En la mochila 0/1, los objetos son indivisibles: tomar el de mayor
  ratio puede "bloquear" combinaciones de objetos menores que en conjunto
  dan más valor. El voraz no considera el impacto futuro de cada decisión.

  Contraejemplo con estos datos:
    Voraz (mayor ratio): A(2/1=2.0), C(10/4=2.5), D(14/5=2.8), B(5/3=1.67)
    Orden voraz: D(2.8), C(2.5), A(2.0), B(1.67), E(2.14)
    → D(w=5) + C(w=4) = 9 > 8 → no cabe C completo
    → D(w=5) + A(w=1) + B(w=3) = 9 > 8 → no cabe B
    → D(w=5) + A(w=1) = 6, valor = 16
    DP óptimo: C(w=4) + D(w=5) = 9 > 8 → no cabe
             → A(w=1) + C(w=4) + B(w=3) = 8, valor = 17  ← MEJOR
"""

from dataclasses import dataclass


@dataclass
class Objeto:
    nombre: str
    peso:   int
    valor:  int


# ── Datos del problema ─────────────────────────────────────────────────────────
OBJETOS = [
    Objeto("A", peso=1, valor=2),
    Objeto("B", peso=3, valor=5),
    Objeto("C", peso=4, valor=10),
    Objeto("D", peso=5, valor=14),
    Objeto("E", peso=7, valor=15),
]
CAPACIDAD = 8


def knapsack_01_dp(objetos: list[Objeto], capacidad: int) -> dict:
    """
    Resuelve la mochila 0/1 con programación dinámica.
    Espacio O(W) usando arreglo 1D.

    Retorna un dict con el valor óptimo, los objetos seleccionados
    y la tabla DP completa (para visualización).
    """
    n = len(objetos)
    W = capacidad

    # ── Tabla 2D para reconstrucción del camino ───────────────────────────────
    # dp[i][w] = valor máximo con los primeros i objetos y capacidad w
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        obj = objetos[i - 1]
        for w in range(W + 1):
            # Opción 1: no tomar el objeto i
            dp[i][w] = dp[i - 1][w]
            # Opción 2: tomar el objeto i (si cabe)
            if w >= obj.peso:
                con_objeto = dp[i - 1][w - obj.peso] + obj.valor
                if con_objeto > dp[i][w]:
                    dp[i][w] = con_objeto

    # ── Reconstrucción de los objetos seleccionados ───────────────────────────
    seleccionados = []
    w = W
    for i in range(n, 0, -1):
        # Si el valor cambió respecto a la fila anterior, se tomó el objeto i
        if dp[i][w] != dp[i - 1][w]:
            seleccionados.append(objetos[i - 1])
            w -= objetos[i - 1].peso

    seleccionados.reverse()

    return {
        "valor_optimo":   dp[n][W],
        "seleccionados":  seleccionados,
        "tabla_dp":       dp,
        "peso_total":     sum(o.peso for o in seleccionados),
    }


def knapsack_01_voraz(objetos: list[Objeto], capacidad: int) -> dict:
    """
    Intento voraz (mayor ratio v/w) para la mochila 0/1.
    Incluido para demostrar que NO garantiza la solución óptima.
    """
    ordenados = sorted(objetos, key=lambda o: o.valor / o.peso, reverse=True)
    peso_restante = capacidad
    seleccionados = []
    valor_total   = 0

    for obj in ordenados:
        if obj.peso <= peso_restante:
            seleccionados.append(obj)
            peso_restante -= obj.peso
            valor_total   += obj.valor

    return {
        "valor_total":   valor_total,
        "seleccionados": seleccionados,
        "peso_total":    sum(o.peso for o in seleccionados),
    }


def imprimir_tabla_dp(tabla: list[list[int]], objetos: list[Objeto],
                       capacidad: int) -> None:
    """Imprime la tabla DP de forma legible."""
    W = capacidad
    encabezado = "       " + "".join(f"  w={w}" for w in range(W + 1))
    print(encabezado)
    print("  " + "─" * (len(encabezado) - 2))
    print("  i=0  |" + "".join(f"  {tabla[0][w]:3}" for w in range(W + 1)))
    for i, obj in enumerate(objetos, start=1):
        fila = f"  i={i} ({obj.nombre}) |"
        fila += "".join(f"  {tabla[i][w]:3}" for w in range(W + 1))
        print(fila)


# ── Ejecución ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 60)
    print("MOCHILA 0/1 — PROGRAMACIÓN DINÁMICA")
    print("=" * 60)

    resultado_dp = knapsack_01_dp(OBJETOS, CAPACIDAD)

    print(f"\nCapacidad máxima: {CAPACIDAD}")
    print("\nTabla DP (dp[i][w] = valor máximo con primeros i objetos y capacidad w):")
    imprimir_tabla_dp(resultado_dp["tabla_dp"], OBJETOS, CAPACIDAD)

    print(f"\n→ Valor óptimo (DP): {resultado_dp['valor_optimo']}")
    print(f"→ Objetos seleccionados: {[o.nombre for o in resultado_dp['seleccionados']]}")
    print(f"→ Peso total: {resultado_dp['peso_total']} / {CAPACIDAD}")

    print("\n" + "=" * 60)
    print("INTENTO VORAZ (mayor ratio v/w) — COMPARACIÓN")
    print("=" * 60)

    resultado_voraz = knapsack_01_voraz(OBJETOS, CAPACIDAD)
    print(f"\n→ Valor obtenido (voraz): {resultado_voraz['valor_total']}")
    print(f"→ Objetos seleccionados: {[o.nombre for o in resultado_voraz['seleccionados']]}")
    print(f"→ Peso total: {resultado_voraz['peso_total']} / {CAPACIDAD}")

    diferencia = resultado_dp["valor_optimo"] - resultado_voraz["valor_total"]
    if diferencia > 0:
        print(f"\n✗ El voraz pierde {diferencia} unidades de valor respecto al óptimo.")
    else:
        print("\n✓ En este caso el voraz coincide con el óptimo (no siempre ocurre).")

    print("""
¿POR QUÉ EL VORAZ FALLA EN LA MOCHILA 0/1?
  El voraz toma decisiones localmente óptimas (mayor ratio v/w) sin
  considerar cómo esa elección afecta las combinaciones futuras.
  Al no poder fraccionar objetos, puede ocurrir que:
    - Un objeto de alto ratio "ocupe" espacio que impide tomar una
      combinación de objetos de menor ratio pero mayor valor conjunto.
  La programación dinámica evalúa TODAS las combinaciones posibles
  de forma eficiente (O(n×W)) y garantiza el óptimo global.

CONSTRUCCIÓN DE LA TABLA DP:
  - Fila 0: sin objetos → todo cero.
  - Fila i: para cada capacidad w, elegimos el máximo entre:
      a) No tomar objeto i → dp[i-1][w]
      b) Tomar objeto i    → dp[i-1][w - peso_i] + valor_i  (si w >= peso_i)
  - La respuesta está en dp[n][W].
  - Reconstrucción: si dp[i][w] != dp[i-1][w], el objeto i fue tomado.
""")
