import functools

from utils import measure_time


def fib(n: int) -> int:
    """ Klasická naivní rekurzvní implementace """
    pass


def fib_mem(n: int, lookup: dict[int, int]) -> int:
    """ Rekurzivní implementace při chytrém použití vlastní 'paměti' """
    pass

@functools.cache
def fib_cache(n: int) -> int:
    """ Naivní implementace s cache anotací """
    pass



def main() -> None:
    lookup: dict[int, int] = {}

    # a = 20 # to je hned
    a = 30 # to už chvilku trvá
    # a = 40 # za jak dlouho se asi dočkáme?

    measure_time(lambda: fib_cache(a), 100)
    measure_time(lambda: fib_mem(a, lookup), 100)
    measure_time(lambda: fib(a))


if __name__ == "__main__":
    main()