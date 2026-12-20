from search_method.search import get_method


def test_busca_por_nombre_exacto():
    resultado = get_method("print")

    assert resultado.startswith("print: Mostrar un mensaje en la terminal.")
    assert "Ejemplo: print('Hola mundo')" in resultado


def test_busca_por_alias():
    resultado = get_method("imprimir")

    assert resultado.startswith("imprimir: usar print")
    assert "Ejemplo: print('Hola mundo')" in resultado


def test_ignora_mayusculas_y_espacios():
    resultado = get_method("  IMPRIMIR  ")

    assert resultado.startswith("imprimir: usar print")


def test_varios_metodos_con_el_mismo_alias():
    resultado = get_method("eliminar")

    assert resultado.startswith("eliminar: usar pop o remove")
    assert "pop:" in resultado
    assert "remove:" in resultado


def test_metodo_inexistente():
    assert get_method("nonexistent") == "Método no encontrado"
