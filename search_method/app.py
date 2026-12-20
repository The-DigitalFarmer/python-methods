#import pyttsx3
from textual.app import App
from textual.widgets import Footer, Header, Input, Label, ListItem, ListView

from .search import get_method

#engine = pyttsx3.init()

def main():
    app = TodoApp()
    app.run()


class TodoApp(App):
    TITLE = "Python Methods"

    SUB_TITLE = "Search for a method or alias"

    CSS = """
    Input { 
        border: round teal;
    }
    ListItem {
        height: auto;
        padding: 1 2;
        margin-bottom: 1;
    }
    ListView {
        height: 1fr;
        padding: 1;
    }
    """
    BINDINGS = (("escape", "quit", "Quit"), ("ctrl+t", "done", "Done"),)

    def compose(self):
        yield Header()
        yield ListView()
        yield Input(placeholder="what method are you going to look for?")
        yield Footer()

    def on_input_submitted(self, event):
        result = get_method(event.value)

        self.query_one(ListView).append(ListItem(Label(result)))
        event.input.clear()

        #engine.say(result)
        #engine.runAndWait()

    def action_done(self):
        todos = self.query_one(ListView)
        if todos.highlighted_child:
            todos.highlighted_child.remove()


if __name__ == "__main__":
    main()
