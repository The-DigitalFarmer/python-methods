from search_method.search import get_method


def test_busca_por_nombre_exacto():
    resultado = get_method("print")

    assert resultado.startswith("Print: Mostrar un mensaje en la terminal.")
    assert "Ejemplo: print('Hola mundo')" in resultado


def test_busca_por_alias():
    resultado = get_method("imprimir")

    assert resultado.startswith("Imprimir: usar print")
    assert "Ejemplo: print('Hola mundo')" in resultado


def test_ignora_mayusculas_y_espacios():
    resultado = get_method("  IMPRIMIR  ")

    assert resultado.startswith("Imprimir: usar print")


def test_varios_metodos_con_el_mismo_alias():
    resultado = get_method("eliminar")

    assert resultado.startswith("Eliminar: usar pop o remove")
    assert "Pop:" in resultado
    assert "Remove:" in resultado


def test_metodo_inexistente():
    assert get_method("nonexistent") == "Método no encontrado"


def test_busca_por_descripcion_en_lenguaje_natural():
    resultado = get_method("imprimir en la terminal")

    assert resultado.startswith("Imprimir en la terminal: usar print")
    assert "Ejemplo: print('Hola mundo')" in resultado


def test_busca_alias_de_varias_palabras():
    resultado = get_method("valor absoluto")

    assert resultado.startswith("Valor absoluto: usar abs")
    assert "Ejemplo: abs(-7)" in resultado


def test_ignora_acentos():
    assert get_method("MÁXIMO").startswith("Maximo: usar max")


def test_consulta_con_nombre_y_descripcion():
    resultado = get_method("print = explicacion")

    assert resultado.startswith("Print: Mostrar un mensaje en la terminal.")


def test_consulta_vacia():
    assert "Escribe" in get_method("   ")


def test_descripcion_natural_encuentra_la_funcion_correcta():
    assert get_method("mostrar texto en pantalla").startswith(
        "Mostrar texto en pantalla: usar print"
    )
    assert get_method("quitar espacios").startswith(
        "Quitar espacios: usar strip"
    )
    assert get_method("unir dos conjuntos").startswith(
        "Unir dos conjuntos: usar union"
    )
    assert get_method("sacar ultimo elemento").startswith(
        "Sacar ultimo elemento: usar pop"
    )


def test_reconoce_plurales_simples():
    assert get_method("poner en mayusculas").startswith(
        "Poner en mayusculas: usar upper"
    )
    assert get_method("quitar espacios").startswith("Quitar espacios: usar strip")


def test_frase_sin_metodo_real():
    assert get_method("no existe") == "Método no encontrado"


def test_hola_no_se_confunde_con_los_ejemplos():
    assert get_method("hola") == "Método no encontrado"
    assert get_method("hola mundo") == "Método no encontrado"
    assert "Ejemplo: print('Hola mundo')" in get_method("print")


def test_nuevos_metodos_del_catalogo():
    assert get_method("separar lineas").startswith("Separar lineas: usar splitlines")
    assert get_method("diferencia simetrica").startswith(
        "Diferencia simetrica: usar symmetric_difference"
    )
