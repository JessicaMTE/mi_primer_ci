def sumar(a, b):
    return a + b

def test_suma_correcta():
    assert sumar(2, 3) == 5

def test_suma_incorrecta():
    assert sumar(2, 2) == 4
