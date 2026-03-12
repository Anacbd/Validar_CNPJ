import pytest
from cnpj import validar_cgc


@pytest.mark.parametrize("cgc_input, esperado", [

    ("12.345.678/0001-95", True),
    ("12345678000195", True),

    ("12.345.678/0001-00", False),
    ("111.111.111-11", False),

    ("", False),
    ("teste", False),

    ("12345678000195", True),

    ("00.000.000/0000-00", False),
    ("11.111.111/1111-11", False),
    ("22.222.222/2222-22", False),
    ("33.333.333/3333-33", False),
    ("44.444.444/4444-44", False),
    ("55.555.555/5555-55", False),
    ("66.666.666/6666-66", False),
    ("77.777.777/7777-77", False),
    ("88.888.888/8888-88", False),
    ("99.999.999/9999-99", False),

    ("00.000.000", False),

])

def test_validacao_cgc_variados(cgc_input, esperado):

    assert validar_cgc(cgc_input) == esperado