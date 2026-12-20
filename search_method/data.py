# Catálogo de métodos.
#
# Cada entrada es un diccionario con estos campos:
# description -> qué hace el método
# example     -> código de ejemplo
# aliases     -> otras palabras para encontrarlo
# category    -> grupo al que pertenece

catalog = {
    # Funciones y tipos
    "print": {
        "description": "Mostrar un mensaje en la terminal.",
        "example": "print('Hola mundo')  # Hola mundo",
        "aliases": ["imprimir", "mostrar"],
        "category": "funciones",
    },
    "input": {
        "description": "Pedir un dato al usuario y devolverlo como texto.",
        "example": "nombre = input('Nombre: ')  # el usuario escribe Ana",
        "aliases": ["pedir", "solicitar"],
        "category": "funciones",
    },
    "type": {
        "description": "Saber de qué tipo es un valor.",
        "example": "type(42)  # <class 'int'>",
        "aliases": ["tipo"],
        "category": "funciones",
    },
    "len": {
        "description": "Contar cuántos elementos tiene una colección o un texto.",
        "example": "len([1, 2, 3])  # 3",
        "aliases": ["longitud", "cantidad"],
        "category": "funciones",
    },
    "str": {
        "description": "Convertir un valor a texto.",
        "example": "str(42)  # '42'",
        "aliases": ["texto", "letra"],
        "category": "funciones",
    },
    "int": {
        "description": "Convertir un valor a número entero.",
        "example": "int('42')  # 42",
        "aliases": ["entero", "número", "numero"],
        "category": "funciones",
    },
    "float": {
        "description": "Convertir un valor a número decimal.",
        "example": "float('3.14')  # 3.14",
        "aliases": ["decimal"],
        "category": "funciones",
    },
    "bool": {
        "description": "Convertir un valor a True o False.",
        "example": "bool([])  # False",
        "aliases": ["booleano"],
        "category": "funciones",
    },
    "list": {
        "description": "Crear una lista a partir de una colección.",
        "example": "list('abc')  # ['a', 'b', 'c']",
        "aliases": ["lista"],
        "category": "funciones",
    },
    "tuple": {
        "description": "Crear una tupla a partir de una colección.",
        "example": "tuple([1, 2])  # (1, 2)",
        "aliases": ["tupla"],
        "category": "funciones",
    },
    "dict": {
        "description": "Crear un diccionario con pares de clave y valor.",
        "example": "dict(nombre='Ana', edad=18)  # {'nombre': 'Ana', 'edad': 18}",
        "aliases": ["diccionario"],
        "category": "funciones",
    },
    "set": {
        "description": "Crear un conjunto sin elementos repetidos.",
        "example": "set([1, 1, 2, 3])  # {1, 2, 3}",
        "aliases": ["conjunto", "sin duplicados"],
        "category": "funciones",
    },
    "range": {
        "description": "Crear una secuencia de números enteros.",
        "example": "list(range(1, 4))  # [1, 2, 3]",
        "aliases": ["generar", "secuencia"],
        "category": "funciones",
    },
    "sum": {
        "description": "Sumar todos los números de una colección.",
        "example": "sum([1, 2, 3])  # 6",
        "aliases": ["sumar"],
        "category": "funciones",
    },
    "max": {
        "description": "Obtener el valor más grande.",
        "example": "max([3, 7, 2])  # 7",
        "aliases": ["máximo", "maximo"],
        "category": "funciones",
    },
    "min": {
        "description": "Obtener el valor más pequeño.",
        "example": "min([3, 7, 2])  # 2",
        "aliases": ["mínimo", "minimo"],
        "category": "funciones",
    },
    "abs": {
        "description": "Obtener el valor absoluto de un número.",
        "example": "abs(-7)  # 7",
        "aliases": ["valor absoluto"],
        "category": "funciones",
    },
    "round": {
        "description": "Redondear un número a una cantidad de decimales.",
        "example": "round(3.14159, 2)  # 3.14",
        "aliases": ["redondear"],
        "category": "funciones",
    },
    "sorted": {
        "description": "Crear una lista nueva con los elementos ordenados.",
        "example": "sorted([3, 1, 2])  # [1, 2, 3]",
        "aliases": ["lista ordenada"],
        "category": "funciones",
    },
    "enumerate": {
        "description": "Recorrer una colección con su índice y su valor.",
        "example": "list(enumerate(['a', 'b']))  # [(0, 'a'), (1, 'b')]",
        "aliases": ["enumerar", "índice", "indice"],
        "category": "funciones",
    },
    "zip": {
        "description": "Unir varias colecciones elemento por elemento.",
        "example": "list(zip([1, 2], ['a', 'b']))  # [(1, 'a'), (2, 'b')]",
        "aliases": ["emparejar"],
        "category": "funciones",
    },
    "any": {
        "description": "Saber si al menos un elemento es verdadero.",
        "example": "any([False, True, False])  # True",
        "aliases": ["alguno"],
        "category": "funciones",
    },
    "all": {
        "description": "Saber si todos los elementos son verdaderos.",
        "example": "all([True, True, False])  # False",
        "aliases": ["todos"],
        "category": "funciones",
    },

    # Métodos de texto
    "lower": {
        "description": "Convertir todas las letras a minúsculas.",
        "example": "'HOLA'.lower()  # 'hola'",
        "aliases": ["minúscula", "minuscula"],
        "category": "texto",
    },
    "upper": {
        "description": "Convertir todas las letras a mayúsculas.",
        "example": "'hola'.upper()  # 'HOLA'",
        "aliases": ["mayúscula", "mayuscula"],
        "category": "texto",
    },
    "strip": {
        "description": "Quitar los espacios del inicio y del final.",
        "example": "'  hola  '.strip()  # 'hola'",
        "aliases": ["espacio", "sobrante"],
        "category": "texto",
    },
    "replace": {
        "description": "Cambiar una parte del texto por otra.",
        "example": "'hola mundo'.replace('mundo', 'Python')  # 'hola Python'",
        "aliases": ["reemplazar", "cambiar"],
        "category": "texto",
    },
    "split": {
        "description": "Separar un texto en una lista usando un separador.",
        "example": "'a,b,c'.split(',')  # ['a', 'b', 'c']",
        "aliases": ["separar"],
        "category": "texto",
    },
    "join": {
        "description": "Unir varios textos usando un separador.",
        "example": "'-'.join(['a', 'b', 'c'])  # 'a-b-c'",
        "aliases": ["unir"],
        "category": "texto",
    },
    "startswith": {
        "description": "Comprobar si el texto empieza con algo.",
        "example": "'hola'.startswith('ho')  # True",
        "aliases": ["prefijo"],
        "category": "texto",
    },
    "endswith": {
        "description": "Comprobar si el texto termina con algo.",
        "example": "'foto.png'.endswith('.png')  # True",
        "aliases": ["sufijo"],
        "category": "texto",
    },
    "find": {
        "description": "Obtener la posición de un texto; devuelve -1 si no aparece.",
        "example": "'hola'.find('la')  # 2",
        "aliases": ["buscar texto"],
        "category": "texto",
    },

    # Métodos de listas
    "append": {
        "description": "Agregar un elemento al final de la lista.",
        "example": "lista = [1, 2]\nlista.append(3)  # [1, 2, 3]",
        "aliases": ["agregar", "añadir"],
        "category": "listas",
    },
    "pop": {
        "description": "Quitar un elemento por su posición y devolverlo.",
        "example": "lista = [1, 2, 3]\nultimo = lista.pop()  # 3\n# lista queda [1, 2]",
        "aliases": ["eliminar", "quitar", "borrar"],
        "category": "listas",
    },
    "remove": {
        "description": "Quitar la primera aparición de un valor.",
        "example": "lista = [1, 2, 2]\nlista.remove(2)  # [1, 2]",
        "aliases": ["eliminar", "quitar", "borrar"],
        "category": "listas",
    },
    "sort": {
        "description": "Ordenar la lista original.",
        "example": "lista = [3, 1, 2]\nlista.sort()  # [1, 2, 3]",
        "aliases": ["ordenar"],
        "category": "listas",
    },
    "extend": {
        "description": "Agregar todos los elementos de otra colección al final.",
        "example": "lista = [1]\nlista.extend([2, 3])  # [1, 2, 3]",
        "aliases": ["extender"],
        "category": "listas",
    },
    "insert": {
        "description": "Insertar un elemento en una posición.",
        "example": "lista = [1, 3]\nlista.insert(1, 2)  # [1, 2, 3]",
        "aliases": ["insertar"],
        "category": "listas",
    },
    "count": {
        "description": "Contar cuántas veces aparece un valor.",
        "example": "[1, 2, 2, 3].count(2)  # 2",
        "aliases": ["apariciones"],
        "category": "listas",
    },
    "reverse": {
        "description": "Dar la vuelta a la lista original.",
        "example": "lista = [1, 2, 3]\nlista.reverse()  # [3, 2, 1]",
        "aliases": ["invertir"],
        "category": "listas",
    },

    # Métodos de diccionarios
    "get": {
        "description": "Obtener el valor de una clave sin fallar si no existe.",
        "example": "datos = {'nombre': 'Ana'}\ndatos.get('edad', 0)  # 0",
        "aliases": ["obtener", "valor por defecto"],
        "category": "diccionarios",
    },
    "keys": {
        "description": "Obtener las claves del diccionario.",
        "example": "list({'a': 1, 'b': 2}.keys())  # ['a', 'b']",
        "aliases": ["claves"],
        "category": "diccionarios",
    },
    "values": {
        "description": "Obtener los valores del diccionario.",
        "example": "list({'a': 1, 'b': 2}.values())  # [1, 2]",
        "aliases": ["valores"],
        "category": "diccionarios",
    },
    "items": {
        "description": "Obtener los pares de clave y valor.",
        "example": "list({'a': 1, 'b': 2}.items())  # [('a', 1), ('b', 2)]",
        "aliases": ["pares"],
        "category": "diccionarios",
    },
    "update": {
        "description": "Agregar o actualizar varios pares a la vez.",
        "example": "datos = {'a': 1}\ndatos.update(b=2)  # {'a': 1, 'b': 2}",
        "aliases": ["actualizar"],
        "category": "diccionarios",
    },

    # Métodos de conjuntos
    "add": {
        "description": "Agregar un elemento a un conjunto.",
        "example": "datos = {1, 2}\ndatos.add(3)  # {1, 2, 3}",
        "aliases": ["agregar al conjunto"],
        "category": "conjuntos",
    },
    "union": {
        "description": "Combinar dos conjuntos sin repetir elementos.",
        "example": "{1, 2}.union({2, 3})  # {1, 2, 3}",
        "aliases": ["unión", "union"],
        "category": "conjuntos",
    },
    "intersection": {
        "description": "Obtener los elementos que están en ambos conjuntos.",
        "example": "{1, 2}.intersection({2, 3})  # {2}",
        "aliases": ["intersección", "interseccion"],
        "category": "conjuntos",
    },
    "difference": {
        "description": "Obtener los elementos que solo están en el primer conjunto.",
        "example": "{1, 2}.difference({2, 3})  # {1}",
        "aliases": ["diferencia"],
        "category": "conjuntos",
    },
}
