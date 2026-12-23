import sys

from search_method.app import main


def test_cli_busca_por_descripcion(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["pymethod", "imprimir", "en", "la", "terminal"])

    main()

    salida = capsys.readouterr().out
    assert salida.startswith("Imprimir en la terminal: usar print")
    assert "Ejemplo: print('Hola mundo')" in salida
