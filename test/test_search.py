from search_method.search import get_method


def test_get_method():
    # Test case 1: Method exists in catalog
    method = "print"
    expected_output = "Imprimir en la terminal <print('Hola mundo')>"
    assert get_method(method) == expected_output

    # Test case 2: Method exists as an alias in catalog
    method = "imprimir"
    expected_output = "print"
    assert get_method(method) == expected_output

    # Test case 3: Method does not exist in catalog
    method = "nonexistent"
    expected_output = "Metodo no encontrado"
    assert get_method(method) == expected_output