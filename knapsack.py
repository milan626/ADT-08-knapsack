from utils import measure_time


def load_data(path: str) -> tuple[list[float], list[int]]:
    scores: list[float] = [] # rating
    times: list[int] = [] # délky v sekundách

    return scores, times


def knapsack_backtrack(capacity: int, times: list[int], scores: list[float],
                       n: int) -> float:
    """
    Princip naivního rekurzivního řešení:
        Vložím tam aktuální (n-tou) písničku -> jedu dál na další písničku
        nebo
        Nevložím aktuální písničku -> jedu dál na další písničku
        Zvolím tu lepší z těchto možností
        Ale pozor na zastavovací podmínky a další ošetření

    Args:
        capacity: Zbývající volná kapacita ve sekundách.
        times: Seznam délek všech dostupných písniček.
        scores: Seznam hodnocení všech dostupných písniček.
        n: Řádek aktuálně zpracovávané písničky (viz obrázek stromu).

    Returns:
        Maximum dosaženého skóre
    """

    return -1.0


def knapsack_mem(capacity: int, times: list[int], scores: list[float], n: int,
                 mem: dict[tuple[int, int], float]) -> float:
    """
        Základ z naivní varianty, ale s použitím vlastní 'paměti' podobně jako u fib.
        
        Ps. Mám-li tuple hashovatelných hodnot jako (str, int, bool),
            tak lze celý tento tuple použít jako klíč ve slovníku, porovnávat atd.  
    """

    return -1.0


def main() -> None:
    values, weights = load_data("data/songs copy.txt")
    capacity = 4 * 60 # čtyři minuty

    mem: dict[tuple[int, int], float] = {}
    print(measure_time(lambda: knapsack_mem(capacity, weights, values, 0, mem)))
    print(measure_time(lambda: knapsack_backtrack(capacity, weights, values, 0)))

if __name__ == "__main__":
    main()