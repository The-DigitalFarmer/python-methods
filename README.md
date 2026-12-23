# Python Methods 🐍

**Why? WHY?!**

I was bored, I'm learning Python, and honestly, I don't want to use AI for everything.

## What the hell does this do?

Not much, actually.

Python Methods is a small interactive terminal application that allows you to search for specific Python methods and get a brief explanation of what each one does.

The goal is simple: practice Python, explore its methods, and understand what they do.

## Is it useful for something a book can't do?

**[Honestly, NO.]**

But damn it, I'm learning!

## Installation

### Requirements

- Python 3.15 or newer.
- Git.
- pipx (recommended).

### Quick install

```bash
git clone https://github.com/The-DigitalFarmer/python-methods.git
cd python-methods
pipx install .
```

If `pymethod` isn't found after installing, add pipx's bin directory to your PATH and restart your terminal:

```bash
pipx ensurepath
```

Then run it:

```bash
pymethod
```

### Alternative: pip

```bash
git clone https://github.com/The-DigitalFarmer/python-methods.git
cd python-methods
python -m pip install .
```

Activate the environment where you installed it before running `pymethod`.

### Run from source (no install)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
pymethod
```

## Usage

Run the application from your terminal:

```bash
pymethod
```

Type what you want to look up and press Enter. You can search by:

- Method name: `print`
- Alias: `imprimir`, `valor absoluto`
- Description in natural language: `imprimir en la terminal`

For example, `imprimir en la terminal` answers with `usar print` and shows its explanation and example.

Inside the interactive app:

- Press Enter to append a result.
- `/help` shows the in-app help.
- `Ctrl+L` clears all results.
- `Escape` quits.

### Quick lookup from the command line

You can also search without opening the interactive interface:

```bash
pymethod print
pymethod imprimir
pymethod imprimir en la terminal
```

Enjoy exploring Python methods!

## Development

```bash
pip install -e .
pytest
```

## Project status

- [x] Basic method search.
- [x] Interactive terminal interface using Textual.
- [x] Command-line execution.
- [x] Expand the method catalog.
- [x] Improve search functionality (aliases, descriptions, accents and simple plurals).
- [x] Quick lookup from the command line.
- [x] Tests with pytest.
- [ ] Add more complex learning features.
- [ ] Explore AI integration as a Python learning guide.

**Still under development!**

---

Made with Python, curiosity, and a questionable amount of free time. 🐍
