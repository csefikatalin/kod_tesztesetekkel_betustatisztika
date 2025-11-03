from feladatok import egyedi_betuk,betuk_szama

def test_egyedi_betuk():
    assert egyedi_betuk("abc") == ['a', 'b', 'c']
    assert egyedi_betuk("sikerült") == ['e', 'i', 'k', 'l', 'r', 's', 't', 'ü']
    assert egyedi_betuk("Helló, Világ!") == ['e', 'g', 'h', 'i', 'l', 'v', 'á', 'ó']
    assert egyedi_betuk("Python 3.12") == ['h', 'n', 'o', 'p', 't', 'y']
    assert egyedi_betuk("Árvíztűrő tükörfúrógép") == ['f', 'g', 'k', 'p', 'r', 't', 'v', 'z', 'á', 'é', 'í', 'ó', 'ö', 'ú', 'ü', 'ő', 'ű']
    assert egyedi_betuk("") == []
    print("test_egyedi_betuk: Minden teszt lefutott")


test_egyedi_betuk()


def test_betuk_szama():
    assert betuk_szama("abc") == {'a': 1, 'b': 1, 'c': 1}
    assert betuk_szama("sikerült") == {'e': 1, 'i': 1, 'k': 1, 'l': 1, 'r': 1, 's': 1, 't': 1, 'ü': 1}
    assert betuk_szama("Helló, Világ!") =={'e': 1, 'g': 1, 'h': 1, 'i': 1, 'l': 3,  'v': 1, 'á': 1, 'ó': 1}
    assert betuk_szama("Python 3.12") == {'h': 1, 'n': 1, 'o': 1, 'p': 1, 't': 1, 'y': 1}
    assert betuk_szama("Árvíztűrő tükörfúrógép") == {'f': 1, 'g': 1, 'k': 1, 'p': 1, 'r': 4, 't': 2, 'v': 1, 'z': 1, 'á': 1, 'é': 1, 'í': 1, 'ó': 1, 'ö': 1, 'ú': 1, 'ü': 1, 'ő': 1, 'ű': 1}
    assert betuk_szama("") == {}
    print("test_betuk_szama: Minden teszt lefutott")


test_betuk_szama()