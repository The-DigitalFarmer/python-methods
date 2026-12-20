from .data import catalog


def describe(name, alias=None):
    """Devuelve el nombre, la descripción y el ejemplo de un método."""
    info = catalog[name]

    if alias:
        return (
            f"{alias}: usar {name}\n"
            f"{info['description']}\n"
            f"Ejemplo: {info['example']}"
        )

    return f"{name}: {info['description']}\nEjemplo: {info['example']}"


def get_method(method):
    """Busca un método por nombre o alias."""
    method = method.lower().strip()

    if method in catalog:
        return describe(method)

    encontrados = []
    for name, info in catalog.items():
        if method in info["aliases"]:
            encontrados.append(name)

    if len(encontrados) == 1:
        return describe(encontrados[0], alias=method)

    if encontrados:
        detalles = "\n\n".join(describe(name) for name in encontrados)
        return f"{method}: usar " + " o ".join(encontrados) + "\n\n" + detalles

    return "Método no encontrado"
