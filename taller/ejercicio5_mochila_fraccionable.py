"""
Ejercicio 5 - Algoritmos Voraces
Mochila Fraccionable (Fractional Knapsack).

Datos del problema:
  Peso máximo del contenedor: 520 toneladas
  Objetos (cantidad, peso_unitario, valor_unitario):
    Objeto 1: q=3, w=210, v=15
    Objeto 2: q=2, w=230, v=50
    Objeto 3: q=4, w=150, v=20
    Objeto 4: q=5, w=40,  v=55
    Objeto 5: q=1, w=500, v=300

Se implementan tres heurísticas voraces:
  H1 – Mayor valor absoluto (v descendente)
  H2 – Menor peso (w ascendente)
  H3 – Mayor relación valor/peso (v/w descendente)  ← óptima para fraccionable

Como los objetos pueden fraccionarse, la heurística H3 (mayor v/w) produce
la solución óptima garantizada (demostrable por intercambio de argumentos).
"""

from dataclasses import dataclass


@dataclass
class Objeto:
    id: int
    cantidad: int       # unidades disponibles
    peso: float         # peso por unidad
    valor: float        # valor por unidad

    @property
    def ratio(self) -> float:
        """Relación valor/peso."""
        return self.valor / self.peso


# ── Datos del problema ─────────────────────────────────────────────────────────
OBJETOS = [
    Objeto(id=1, cantidad=3, peso=210, valor=15),
    Objeto(id=2, cantidad=2, peso=230, valor=50),
    Objeto(id=3, cantidad=4, peso=150, valor=20),
    Objeto(id=4, cantidad=5, peso=40,  valor=55),
    Objeto(id=5, cantidad=1, peso=500, valor=300),
]
CAPACIDAD = 520


def mochila_fraccionable(objetos: list[Objeto], capacidad: float,
                          clave_orden) -> dict:
    """
    Resuelve la mochila fraccionable con una heurística voraz dada.

    Parámetros:
        objetos     : lista de objetos disponibles
        capacidad   : peso máximo del contenedor
        clave_orden : función key para ordenar (define la heurística)

    Retorna un dict con el valor total obtenido y el detalle de selección.
    """
    # Ordenar según la heurística elegida
    ordenados = sorted(objetos, key=clave_orden, reverse=True)

    peso_restante = capacidad
    valor_total   = 0.0
    seleccion     = []  # lista de (objeto_id, fraccion_tomada, peso_tomado, valor_tomado)

    for obj in ordenados:
        if peso_restante <= 0:
            break

        # Peso total disponible de este tipo de objeto
        peso_disponible = obj.cantidad * obj.peso

        if peso_disponible <= peso_restante:
            # Tomamos todas las unidades completas
            fraccion     = 1.0
            peso_tomado  = peso_disponible
            valor_tomado = obj.cantidad * obj.valor
        else:
            # Tomamos solo la fracción que cabe
            fraccion     = peso_restante / peso_disponible
            peso_tomado  = peso_restante
            valor_tomado = fraccion * obj.cantidad * obj.valor

        peso_restante -= peso_tomado
        valor_total   += valor_tomado
        seleccion.append({
            "objeto_id":    obj.id,
            "fraccion":     round(fraccion, 4),
            "peso_tomado":  round(peso_tomado, 2),
            "valor_tomado": round(valor_tomado, 4),
        })

    return {
        "valor_total":    round(valor_total, 4),
        "peso_usado":     round(capacidad - peso_restante, 2),
        "seleccion":      seleccion,
    }


def imprimir_resultado(nombre: str, resultado: dict) -> None:
    print(f"\n{'─'*55}")
    print(f"Heurística: {nombre}")
    print(f"  Valor total : {resultado['valor_total']:.4f}")
    print(f"  Peso usado  : {resultado['peso_usado']} / {CAPACIDAD}")
    print("  Detalle:")
    for item in resultado["seleccion"]:
        print(f"    Objeto {item['objeto_id']}: fracción={item['fraccion']:.4f}, "
              f"peso={item['peso_tomado']}, valor={item['valor_tomado']:.4f}")


# ── Ejecución ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    heuristicas = [
        ("H1 – Mayor valor absoluto",   lambda o: o.valor),
        ("H2 – Menor peso",             lambda o: -o.peso),   # negativo para orden desc
        ("H3 – Mayor ratio valor/peso", lambda o: o.ratio),
    ]

    resultados = {}
    for nombre, clave in heuristicas:
        res = mochila_fraccionable(OBJETOS, CAPACIDAD, clave)
        resultados[nombre] = res
        imprimir_resultado(nombre, res)

    print(f"\n{'='*55}")
    print("COMPARACIÓN DE HEURÍSTICAS")
    print(f"{'Heurística':<35} {'Valor Total':>12}")
    print("-" * 50)
    for nombre, res in resultados.items():
        print(f"{nombre:<35} {res['valor_total']:>12.4f}")

    mejor = max(resultados, key=lambda k: resultados[k]["valor_total"])
    print(f"\n→ Mejor heurística: {mejor}")

    print("""
JUSTIFICACIÓN:
  La heurística H3 (mayor ratio v/w) produce la solución ÓPTIMA para
  la mochila fraccionable. Demostración por intercambio (exchange argument):
  si en la solución óptima hubiera un objeto con menor ratio que otro
  disponible, podríamos intercambiar una fracción y aumentar el valor
  total sin violar la capacidad — contradicción con la optimalidad.

  H1 (mayor valor) puede desperdiciar capacidad en objetos pesados de
  alto valor absoluto pero bajo ratio.
  H2 (menor peso) puede llenar la mochila con objetos baratos y ligeros,
  dejando fuera objetos de alto valor.
""")
