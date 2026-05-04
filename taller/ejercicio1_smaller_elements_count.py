"""
Ejercicio 1 - Divide y Vencerás
Smaller Elements Count: Para cada posición A[i], contar cuántos elementos
a su derecha son menores que él.

Estrategia: Merge Sort modificado.
- Durante la fase de merge, cuando un elemento del subarreglo derecho
  se coloca antes que uno del izquierdo, significa que ese elemento
  derecho es menor que todos los elementos restantes del subarreglo
  izquierdo → se acumulan esos conteos.

Complejidad: O(n log n) tiempo, O(n) espacio auxiliar.
"""


def smaller_elements_count(arr: list[int]) -> list[int]:
    """
    Retorna una lista donde result[i] = cantidad de elementos a la derecha
    de arr[i] que son estrictamente menores que arr[i].
    """
    n = len(arr)
    # Trabajamos con pares (valor, índice_original) para rastrear posiciones
    indexed = list(enumerate(arr))
    counts = [0] * n

    def merge_sort(pairs: list) -> list:
        if len(pairs) <= 1:
            return pairs

        mid = len(pairs) // 2
        left = merge_sort(pairs[:mid])
        right = merge_sort(pairs[mid:])

        return merge(left, right)

    def merge(left: list, right: list) -> list:
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            # Si el elemento derecho es menor, todos los elementos restantes
            # de 'left' (desde i en adelante) tienen un elemento menor a su derecha
            if left[i][1] > right[j][1]:
                # right[j] es menor que left[i..end], acumulamos para cada uno
                # Nota: el conteo exacto se acumula elemento a elemento
                result.append(right[j])
                j += 1
            else:
                # left[i] <= right[j]: los j elementos ya procesados de 'right'
                # son todos menores que left[i] y están a su derecha original
                counts[left[i][0]] += j
                result.append(left[i])
                i += 1

        # Elementos restantes de 'left': todos los j elementos de 'right'
        # ya procesados son menores y estaban a su derecha
        while i < len(left):
            counts[left[i][0]] += j
            result.append(left[i])
            i += 1

        while j < len(right):
            result.append(right[j])
            j += 1

        return result

    merge_sort(indexed)
    return counts


# ── Tests ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    casos = [
        ([5, 2, 6, 1, 3], [3, 1, 2, 0, 0]),
        ([1, 2, 3, 4, 5], [0, 0, 0, 0, 0]),   # arreglo ascendente
        ([5, 4, 3, 2, 1], [4, 3, 2, 1, 0]),   # arreglo descendente
        ([2, 2, 2, 2],    [0, 0, 0, 0]),       # todos iguales
    ]

    for arr, esperado in casos:
        resultado = smaller_elements_count(arr)
        estado = "✓" if resultado == esperado else "✗"
        print(f"{estado} arr={arr}")
        print(f"    Esperado : {esperado}")
        print(f"    Obtenido : {resultado}\n")
