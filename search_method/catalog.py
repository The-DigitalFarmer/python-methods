"""Catálogo de métodos con búsquedas exactas por nombre y alias."""

from .models import normalize


class Catalog:
    """Colección de métodos cargados desde data.py."""

    def __init__(self, methods):
        self.methods = list(methods)
        self.by_name = {}
        for method in self.methods:
            self.by_name[normalize(method.name)] = method

    def get(self, name):
        """Busca un método por su nombre exacto."""
        return self.by_name.get(normalize(name))

    def find_by_alias(self, alias):
        """Devuelve todos los métodos que tienen ese alias exacto."""
        wanted = normalize(alias)
        matches = []
        for method in self.methods:
            for method_alias in method.aliases:
                if normalize(method_alias) == wanted:
                    matches.append(method)
                    break
        return matches
