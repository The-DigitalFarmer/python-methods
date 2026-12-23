"""Búsqueda de métodos por nombre, alias o descripción."""

from .catalog import Catalog
from .data import catalog as default_catalog
from .models import normalize, tokenize

# Palabras que no aportan al significado de una búsqueda.
STOPWORDS = {
    "a", "al", "algo", "como", "con", "de", "del", "el", "en", "es",
    "esta", "este", "existe", "existen", "hacer", "la", "las", "lo",
    "los", "mas", "me", "mi", "no", "o", "para", "poner", "por", "que",
    "se", "sirve", "sirven", "su", "un", "una", "uno", "unos", "unas",
    "usar", "y", "ya",
}


class MethodSearcher:
    """Busca métodos por nombre exacto, alias o descripción."""

    def __init__(self, catalog=None):
        if catalog is None:
            catalog = Catalog(default_catalog)
        self.catalog = catalog

    def search(self, user_input):
        """Resuelve la consulta y devuelve una respuesta lista para mostrar."""
        query = normalize(user_input)
        if query == "":
            return "Escribe un método o una descripción para buscar."

        # 1. Nombre exacto: print
        method = self.catalog.get(query)
        if method is not None:
            return method.explain()

        # 2. Alias exacto: imprimir, valor absoluto
        matches = self.catalog.find_by_alias(query)
        if len(matches) == 1:
            return matches[0].explain(alias=query)
        if len(matches) > 0:
            return self._format_multiple(query, matches)

        # 3. Lenguaje natural: "imprimir en la terminal"
        matches = self._find_by_description(query)
        if len(matches) == 0:
            return "Método no encontrado"
        if len(matches) > 1:
            return self._format_multiple(query, matches)

        method = matches[0]
        name = normalize(method.name)
        if self._contains_phrase(query, name):
            return method.explain()
        return method.explain(alias=query)

    def _find_by_description(self, query):
        tokens = self._useful_tokens(query)
        if len(tokens) == 0:
            return []

        best_score = 0
        best_methods = []
        for method in self.catalog.methods:
            if not self._has_any_match(method, tokens):
                continue
            score = self._score(method, tokens, query)
            if score > best_score:
                best_score = score
                best_methods = [method]
            elif score == best_score:
                best_methods.append(method)
        return best_methods

    def _useful_tokens(self, query):
        tokens = tokenize(query)
        useful_tokens = []
        for token in tokens:
            if token not in STOPWORDS:
                useful_tokens.append(token)
        return useful_tokens

    def _has_any_match(self, method, tokens):
        """Recorre la entrada y comprueba si algún token existe en el método."""
        method_words = set(tokenize(method.name))
        for alias in method.aliases:
            for word in tokenize(alias):
                method_words.add(word)
        for word in tokenize(method.description):
            method_words.add(word)

        for token in tokens:
            if self._matches_any(token, method_words):
                return True
        return False

    def _score(self, method, query_tokens, query):
        score = 0
        name = normalize(method.name)
        name_words = set(tokenize(method.name))

        aliases = []
        alias_words = set()
        for alias in method.aliases:
            normalized_alias = normalize(alias)
            aliases.append(normalized_alias)
            for word in tokenize(alias):
                alias_words.add(word)

        description_words = set(tokenize(method.description))

        if name == query:
            score += 100
        if query in aliases:
            score += 95

        # Alias de varias palabras contenido en la consulta.
        for alias in aliases:
            if " " in alias and self._contains_phrase(query, alias):
                score += 45

        # Nombre del método mencionado dentro de una frase.
        if self._contains_phrase(query, name):
            score += 40

        for token in query_tokens:
            if token == name:
                score += 60
            elif self._matches_any(token, name_words):
                score += 20
            if self._matches_any(token, alias_words):
                score += 30
            if self._matches_any(token, description_words):
                score += 8
        return score

    def _matches_any(self, token, words):
        for word in words:
            if self._words_match(token, word):
                return True
        return False

    def _words_match(self, token, word):
        """Compara dos palabras aceptando plurales simples."""
        return (
            token == word
            or token + "s" == word
            or token + "es" == word
            or word + "s" == token
            or word + "es" == token
        )

    def _contains_phrase(self, text, phrase):
        return " " + phrase + " " in " " + text + " "

    def _format_multiple(self, query, methods):
        names = []
        details = []
        for method in methods:
            names.append(method.name)
            details.append(method.explain())
        return (
            query.capitalize() + ": usar " + " o ".join(names)
            + "\n\n" + "\n\n".join(details)
        )


_default_searcher = MethodSearcher()


def get_method(user_input):
    """Busca un método por nombre, alias o descripción."""
    return _default_searcher.search(user_input)


def describe(name, alias=None):
    """Devuelve la explicación de un método por su nombre exacto."""
    method = _default_searcher.catalog.get(name)
    if method is None:
        raise KeyError(name)
    return method.explain(alias=alias)
