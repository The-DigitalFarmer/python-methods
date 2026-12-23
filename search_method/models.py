"""Modelo de un método y utilidades para normalizar texto."""

import re
import unicodedata

_WORD_PATTERN = re.compile(r"[a-z0-9]+")


def normalize(text):
    """Pasa a minúsculas, quita acentos y compacta espacios."""
    decomposed = unicodedata.normalize("NFD", text.lower())
    letters = []
    for char in decomposed:
        if unicodedata.category(char) != "Mn":
            letters.append(char)
    without_accents = "".join(letters)
    return " ".join(without_accents.split())


def tokenize(text):
    """Divide un texto en palabras normalizadas."""
    return _WORD_PATTERN.findall(normalize(text))


class Method:
    """Un método de Python con su explicación, ejemplo y aliases."""

    def __init__(self, name, description, example, aliases, category="funciones"):
        self.name = name
        self.description = description
        self.example = example
        self.aliases = aliases
        self.category = category

    def explain(self, alias=None):
        """Devuelve el texto que ve el usuario para este método."""
        description = self.description.capitalize()
        aliases = ", ".join(self.aliases)
        if aliases == "":
            aliases = "sin alias"
        details = (
            "\nCategoría: " + self.category
            + "\nAlias: " + aliases
        )
        if alias:
            return (
                alias.capitalize() + ": usar " + self.name + "\n"
                + description + "\n"
                + "Ejemplo: " + self.example
                + details
            )
        return (
            self.name.capitalize() + ": " + description
            + "\nEjemplo: " + self.example
            + details
        )
