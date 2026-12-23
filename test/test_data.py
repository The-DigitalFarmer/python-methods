from search_method.data import catalog


def test_cada_metodo_tiene_sus_datos():
    for method in catalog:
        assert method.name
        assert method.description, f"Falta description en {method.name}"
        assert method.example, f"Falta example en {method.name}"
        assert method.category, f"Falta category en {method.name}"
        assert isinstance(method.aliases, tuple), (
            f"aliases debe ser tupla en {method.name}"
        )


def test_nombres_unicos():
    nombres = [method.name for method in catalog]
    assert len(nombres) == len(set(nombres))


def test_alias_en_minuscula():
    for method in catalog:
        for alias in method.aliases:
            assert alias == alias.lower(), (
                f"Alias con mayúsculas: {alias} en {method.name}"
            )


def test_categorias_validas():
    categorias = {"funciones", "texto", "listas", "diccionarios", "conjuntos"}

    for method in catalog:
        assert method.category in categorias, (
            f"Categoría desconocida en {method.name}: {method.category}"
        )
