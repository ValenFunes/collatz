import pytest
from collatz import collatz_sequence, evaluar_rango


# ── Tests funcionales básicos ──────────────────────────────────────────────

def test_collatz_1_es_solo_1():
    """n=1 ya es 1, la secuencia es [1]."""
    assert collatz_sequence(1) == [1]

def test_collatz_termina_en_1():
    """Toda secuencia debe terminar en 1."""
    for n in range(1, 50):
        assert collatz_sequence(n)[-1] == 1

def test_collatz_empieza_con_n():
    """La secuencia debe empezar con el número dado."""
    assert collatz_sequence(6)[0] == 6

def test_collatz_par_divide():
    """Para n par, el siguiente es n//2."""
    seq = collatz_sequence(8)
    assert seq[1] == 4

def test_collatz_impar_aplica_formula():
    """Para n impar, el siguiente es 3n+1."""
    seq = collatz_sequence(3)
    assert seq[1] == 10   # 3*3+1 = 10

def test_collatz_secuencia_conocida():
    """Secuencia conocida de n=6: 6,3,10,5,16,8,4,2,1."""
    assert collatz_sequence(6) == [6, 3, 10, 5, 16, 8, 4, 2, 1]

def test_collatz_longitud_positiva():
    """La secuencia siempre tiene al menos un elemento."""
    for n in range(1, 20):
        assert len(collatz_sequence(n)) >= 1


# ── Validaciones de entrada ────────────────────────────────────────────────

def test_collatz_rechaza_cero():
    with pytest.raises(ValueError):
        collatz_sequence(0)

def test_collatz_rechaza_negativo():
    with pytest.raises(ValueError):
        collatz_sequence(-5)

def test_rango_rechaza_desde_mayor_que_hasta():
    with pytest.raises(ValueError):
        evaluar_rango(10, 5)

def test_rango_rechaza_desde_cero():
    with pytest.raises(ValueError):
        evaluar_rango(0, 5)

def test_rango_valido_contiene_todas_las_claves():
    """El resultado debe tener una entrada por cada n en el rango."""
    resultado = evaluar_rango(1, 5)
    assert set(resultado.keys()) == {1, 2, 3, 4, 5}