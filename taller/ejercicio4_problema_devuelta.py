"""
Ejercicio 4 - Algoritmos Voraces
Problema de la Devuelta (Change-Making Greedy).

Dado un monto (múltiplo de 10.000) y una disponibilidad limitada de billetes
por denominación, determinar la forma de entregar el dinero usando el mínimo
número de billetes. Si no es posible, informarlo.

Denominaciones: [10000, 20000, 50000, 100000]
Disponibilidad:  [3,     2,     1,     5     ]

Estrategia voraz: en cada paso tomar el billete de mayor denominación
posible sin exceder el monto restante, respetando la disponibilidad.

¿Por qué el enfoque voraz funciona aquí?
  Las denominaciones colombianas son "canónicas": cada denominación es
  múltiplo o divisor de las demás de forma que la elección local óptima
  (billete más grande posible) siempre conduce a la solución global óptima.
  Esto se cumple para sistemas monetarios estándar.

¿Cuándo falla el enfoque voraz?
  Con denominaciones arbitrarias (ej: [1, 3, 4] para monto 6), el voraz
  elegiría 4+1+1 = 3 billetes, pero la solución óptima es 3+3 = 2 billetes.
  En esos casos se requiere programación dinámica.
"""


def devuelta_voraz(
    monto: int,
    denominaciones: list[int],
    disponibilidad: list[int],
) -> dict:
    """
    Calcula la entrega de billetes con el mínimo número de billetes.

    Parámetros:
        monto          : valor a entregar (debe ser múltiplo de 10.000)
        denominaciones : lista de denominaciones en orden ascendente o descendente
        disponibilidad : cantidad disponible de cada denominación (mismo orden)

    Retorna un dict con:
        'posible'  : bool
        'billetes' : dict {denominacion: cantidad_usada}
        'total_billetes': int
        'monto_entregado': int
    """
    if monto <= 0:
        raise ValueError("El monto debe ser positivo.")
    if monto % 10_000 != 0:
        raise ValueError("El monto debe ser múltiplo de 10.000.")

    # Ordenar de mayor a menor denominación para la estrategia voraz
    pares = sorted(zip(denominaciones, disponibilidad), reverse=True)

    restante = monto
    uso = {}

    for denom, disp in pares:
        if restante <= 0:
            break
        # Máximos billetes de esta denominación que podemos usar
        cantidad = min(restante // denom, disp)
        if cantidad > 0:
            uso[denom] = cantidad
            restante -= denom * cantidad

    posible = restante == 0
    total_billetes = sum(uso.values()) if posible else 0

    return {
        "posible": posible,
        "billetes": uso if posible else {},
        "total_billetes": total_billetes,
        "monto_entregado": monto - restante if posible else 0,
        "faltante": restante,
    }


def imprimir_resultado(monto: int, resultado: dict) -> None:
    print(f"Monto a entregar: ${monto:,}")
    if resultado["posible"]:
        print(f"✓ Solución encontrada con {resultado['total_billetes']} billete(s):")
        for denom, cant in sorted(resultado["billetes"].items(), reverse=True):
            print(f"   ${denom:>7,}  ×  {cant}")
    else:
        print(f"✗ No es posible entregar exactamente ${monto:,}.")
        print(f"  Faltaron: ${resultado['faltante']:,} que no pueden cubrirse con los billetes disponibles.")


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    denominaciones = [10_000, 20_000, 50_000, 100_000]
    disponibilidad = [3, 2, 1, 5]

    casos_prueba = [
        380_000,   # caso estándar
        10_000,    # mínimo posible
        630_000,   # máximo posible (3×10k + 2×20k + 1×50k + 5×100k)
        640_000,   # imposible (supera el máximo disponible)
        70_000,    # requiere combinación no trivial
    ]

    for monto in casos_prueba:
        resultado = devuelta_voraz(monto, denominaciones, disponibilidad)
        imprimir_resultado(monto, resultado)
        print()

    print("=" * 55)
    print("¿Por qué el voraz funciona con denominaciones estándar?")
    print("  Las denominaciones [10k, 20k, 50k, 100k] son canónicas:")
    print("  cada billete grande 'cubre' exactamente múltiplos de los")
    print("  billetes pequeños, por lo que tomar siempre el mayor")
    print("  disponible garantiza el mínimo número de billetes.")
    print()
    print("¿Cuándo falla el voraz?")
    print("  Con denominaciones [1, 3, 4] y monto 6:")
    print("  Voraz → 4+1+1 = 3 billetes")
    print("  Óptimo → 3+3  = 2 billetes  ← el voraz falla aquí.")
