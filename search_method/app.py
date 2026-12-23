"""Interfaz de terminal y modo de consulta rápida."""

import sys

from pyfiglet import figlet_format
from textual.app import App
from textual.containers import Container
from textual.widgets import Footer, Header, Input, Label, ListItem, ListView, Static

from .search import MethodSearcher


def build_title():
    """Genera el título en bloques usando la fuente pagga de pyfiglet."""
    left = figlet_format("PYTHON", font="pagga").rstrip().splitlines()
    right = figlet_format("METHODS", font="pagga").rstrip().splitlines()
    lines = []
    for i in range(len(left)):
        left_line = left[i].replace("░", " ").strip()
        right_line = right[i].replace("░", " ").strip()
        lines.append("[dim]" + left_line + "[/]   [bold]" + right_line + "[/]")
    return "\n".join(lines)


WELCOME_TEXT = build_title() + "\n\nEncuentra el método que no entiendes sin perderte en documentación infinita."

APP_HELP_TEXT = """Comandos
  /help    Muestra esta ayuda

Atajos
  enter    Buscar lo que escribiste
  ctrl+l   Limpiar los resultados
  esc      Salir de la aplicación

Busca de tres formas
  print                     por nombre
  imprimir                  por alias
  imprimir en la terminal   por descripción"""


class PythonMethodsApp(App):
    """Aplicación interactiva para explorar métodos de Python."""

    TITLE = "Python Methods"
    SUB_TITLE = "Busca. Entiende. Programa."

    CSS = """
    Screen {
        align: center top;
        background: $background;
    }
    Header {
        background: $background;
    }
    Footer {
        background: $background;
    }
    #content {
        width: 100%;
        max-width: 78;
        height: 1fr;
        margin: 1 0 0 0;
        background: $background;
    }
    #welcome {
        width: 1fr;
        height: auto;
        padding: 1 1;
        background: $background;
        text-align: center;
    }
    #chat {
        width: 1fr;
        height: 5;
        margin: 1 0 0 0;
        padding: 1 3 0 3;
        border: none;
        border-left: tall teal;
        background: $surface;
    }
    #search {
        width: 1fr;
        height: 2;
        padding: 0 1;
        border: none;
        background: $surface;
        background-tint: transparent;
    }
    #search:focus {
        border: none;
        background: $surface;
        background-tint: transparent;
    }
    #hints {
        width: 1fr;
        height: 1;
        padding-left: 1;
        color: $text-muted;
        background: $surface;
    }
    #results {
        width: 1fr;
        height: 1fr;
        margin: 1 0;
        padding: 0;
        background: $background;
    }
    ListView {
        background: $background;
    }
    ListItem {
        height: auto;
        margin-bottom: 1;
        padding: 1 2;
        border: round $border;
        background: $background;
    }
    ListItem.-hovered {
        background: $block-hover-background;
    }
    ListItem.-highlight {
        border: round $primary;
        background: $block-cursor-background;
        color: $block-cursor-foreground;
    }
    """
    BINDINGS = (
        ("escape", "quit", "Salir"),
        ("ctrl+l", "clear_results", "Limpiar resultados"),
    )

    def __init__(self, searcher=None):
        super().__init__()
        if searcher is None:
            searcher = MethodSearcher()
        self.searcher = searcher

    def compose(self):
        yield Header(show_clock=True)
        with Container(id="content"):
            yield Static(WELCOME_TEXT, id="welcome")
            with Container(id="chat"):
                yield Input(
                    id="search",
                    placeholder="Busca o describe método..",
                )
                yield Static(
                    "[bold teal]/help[/]"
                    " [dim]ver ayuda[/]   "
                    "[bold teal]esc[/]"
                    " [dim]salir[/]",
                    id="hints",
                )
            yield ListView(id="results")
        yield Footer()

    def on_mount(self):
        self.query_one("#search", Input).focus()

    def on_input_submitted(self, event):
        text = event.value.strip()
        if text.lower() == "/help":
            result = APP_HELP_TEXT
        else:
            result = self.searcher.search(text)
        results = self.query_one("#results", ListView)
        item = ListItem(Label(result))
        results.append(item)
        self.query_one("#welcome", Static).display = False
        event.input.clear()
        results.scroll_end(animate=False)

    def action_clear_results(self):
        results = self.query_one("#results", ListView)
        results.clear()
        self.query_one("#welcome", Static).display = True


def main():
    args = sys.argv[1:]

    searcher = MethodSearcher()

    if len(args) == 0:
        PythonMethodsApp(searcher).run()
        return

    query = " ".join(args)
    print(searcher.search(query))


if __name__ == "__main__":
    main()
