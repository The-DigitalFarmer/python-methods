from search_method.data import catalog


def test_cada_metodo_tiene_sus_datos():
    for name, info in catalog.items():
        assert info["description"], f"Falta description en {name}"
        assert info["example"], f"Falta example en {name}"
        assert info["category"], f"Falta category en {name}"
        assert isinstance(info["aliases"], list), f"aliases debe ser lista en {name}"


def test_alias_en_minuscula():
    for name, info in catalog.items():
        for alias in info["aliases"]:
            assert alias == alias.lower(), f"Alias con mayúsculas: {alias} en {name}"


def test_categorias_validas():
    categorias = {"funciones", "texto", "listas", "diccionarios", "conjuntos"}

    for name, info in catalog.items():
        assert info["category"] in categorias, (
            f"Categoría desconocida en {name}: {info['category']}"
        )
