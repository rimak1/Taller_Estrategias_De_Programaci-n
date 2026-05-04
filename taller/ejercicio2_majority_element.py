"""
Ejercicio 2 - Divide y Vencerás
Majority Element: Determinar si existe un elemento que aparece
estrictamente más de N/2 veces. Si existe, retornarlo; si no, retornar -1.

Estrategia: Boyer-Moore Voting Algorithm (O(n) tiempo, O(1) espacio).
  Fase 1 - Candidato: recorremos el arreglo manteniendo un candidato y
           un contador. Si el contador llega a 0, cambiamos de candidato.
  Fase 2 - Verificación: contamos las ocurrencias reales del candidato
           para confirmar que supera N/2.

Alternativa Divide y Vencerás (también implementada abajo):
  El majority element de un arreglo completo debe ser majority element
  en al menos uno de sus dos mitades. Se divide recursivamente y se
  verifica el candidato ganador.
"""


def majority_element_boyer_moore(arr: list[int]) -> int:
    """
    O(n) tiempo · O(1) espacio — Boyer-Moore Voting.
    """
    if not arr:
        return -1

    # ── Fase 1: encontrar candidato ──────────────────────────────────────────
    candidate = arr[0]
    count = 1

    for num in arr[1:]:
        if count == 0:
            candidate = num
            count = 1
        elif num == candidate:
            count += 1
        else:
            count -= 1

    # ── Fase 2: verificar que el candidato es realmente majority ─────────────
    if arr.count(candidate) > len(arr) // 2:
        return candidate
    return -1


def majority_element_divide_conquer(arr: list[int]) -> int:
    """
    O(n log n) tiempo · O(log n) espacio (pila de recursión) — Divide y Vencerás.
    """
    if not arr:
        return -1

    def _majority(lo: int, hi: int) -> int:
        """Retorna el candidato majority del subarreglo arr[lo..hi]."""
        if lo == hi:
            return arr[lo]

        mid = (lo + hi) // 2
        left_maj  = _majority(lo, mid)
        right_maj = _majority(mid + 1, hi)

        if left_maj == right_maj:
            return left_maj

        # Ambos candidatos son distintos; verificamos cuál domina en [lo..hi]
        left_count  = sum(1 for i in range(lo, hi + 1) if arr[i] == left_maj)
        right_count = sum(1 for i in range(lo, hi + 1) if arr[i] == right_maj)

        return left_maj if left_count > right_count else right_maj

    candidate = _majority(0, len(arr) - 1)

    # Verificación final: el candidato debe superar estrictamente N/2
    if arr.count(candidate) > len(arr) // 2:
        return candidate
    return -1


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    casos = [
        ([2, 2, 1, 1, 1, 2, 2], 2),   # ejemplo del enunciado
        ([3, 3, 4, 2, 4, 4, 2, 4, 4], 4),
        ([1, 2, 3],              -1),  # sin majority
        ([1],                    1),   # un solo elemento
        ([1, 1, 2, 2],          -1),  # empate exacto (no supera N/2)
    ]

    print("=== Boyer-Moore ===")
    for arr, esperado in casos:
        res = majority_element_boyer_moore(arr)
        estado = "✓" if res == esperado else "✗"
        print(f"{estado} arr={arr} → {res}  (esperado {esperado})")

    print("\n=== Divide y Vencerás ===")
    for arr, esperado in casos:
        res = majority_element_divide_conquer(arr)
        estado = "✓" if res == esperado else "✗"
        print(f"{estado} arr={arr} → {res}  (esperado {esperado})")
