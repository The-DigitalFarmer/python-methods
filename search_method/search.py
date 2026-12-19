from .data import catalog


def get_method(method):
    def existe_alias(palabra):
        for valor in catalog.values():
            if palabra in valor[1]:
                return True

        return False
    if method in catalog:
        description = catalog[method][0]
        return  description
    elif existe_alias(method):
        key_coincide = []
        for key_methodo, tuple_submet in catalog.items():
            for submet in tuple_submet:
                for met in submet:
                    if met == method:
                        key_coincide.append(key_methodo)
                        break
        key_method = " ".join(key_coincide)
        return key_method
    else:
        return "Metodo no encontrado"