# logic.py

def fibonacci(limit: int) -> list[int]:
    """
    Berechnet die ersten 'limit' Fibonacci-Zahlen.
    Beispiel: limit = 7 → [0, 1, 1, 2, 3, 5, 8]
    """
    if limit <= 0:
        return []

    # Startwerte der Fibonacci-Folge
    seq = [0, 1]

    # So lange rechnen, bis wir genug Zahlen haben
    while len(seq) < limit:
        next_value = seq[-1] + seq[-2]
        seq.append(next_value)

    # Falls limit 1 ist, nur [0] zurückgeben usw.
    return seq[:limit]


# Zum Testen direkt in der Konsole:
if __name__ == "__main__":
    n = int(input("Wie viele Fibonacci-Zahlen willst du? "))
    print(fibonacci(n))
