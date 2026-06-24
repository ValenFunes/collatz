import sys

def collatz_sequence(n: int) -> list[int]:
    """Devuelve la secuencia de Collatz para n hasta llegar a 1."""
    if n <= 0:
        raise ValueError(f"n debe ser un entero positivo, se recibió: {n}")
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = n * 3 + 1
        sequence.append(n)
    return sequence


def evaluar_rango(desde: int, hasta: int) -> dict:
    """
    Evalúa la conjetura de Collatz para todos los enteros en [desde, hasta].
    Devuelve un dict con la secuencia de cada número.
    """
    if desde <= 0:
        raise ValueError(f"'desde' debe ser >= 1, se recibió: {desde}")
    if hasta <= 0:
        raise ValueError(f"'hasta' debe ser >= 1, se recibió: {hasta}")
    if desde > hasta:
        raise ValueError(f"'desde' ({desde}) no puede ser mayor que 'hasta' ({hasta})")

    resultados = {}
    for n in range(desde, hasta + 1):
        resultados[n] = collatz_sequence(n)
    return resultados


def main():
    # Validación de argumentos
    if len(sys.argv) != 3:
        print("Uso: python collatz.py <desde> <hasta>")
        print("Ejemplo: python collatz.py 1 10")
        sys.exit(1)

    try:
        desde = int(sys.argv[1])
        hasta = int(sys.argv[2])
    except ValueError:
        print("Error: ambos argumentos deben ser números enteros.")
        sys.exit(1)

    try:
        resultados = evaluar_rango(desde, hasta)
    except ValueError as e:
        print(f"Error de validación: {e}")
        sys.exit(1)

    for n, seq in resultados.items():
        print(f"n={n:>4} | pasos={len(seq)-1:>4} | secuencia: {seq}")


if __name__ == "__main__":
    main()