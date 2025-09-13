
# TIPOS DE DATOS

#------------
# TEXTO
#------------

# - str (cadena de caracteres) representa una secuencia de caracteres unicode.
texto = "Cadena de Caracteres"

#------------
# NUMERICOS
#------------

# - int (entero)
numeroEntero = 10

# - float (flotante)
numeroFlotante = 3.14

# - complex (complejo)
numeroComplejo = 2 + 3j

#------------
# SECUENCIA
#------------

# - list (lista) [colección ordenada y mutable]
lista = [1,2,3,4]

# tuple (tupla) [colección ordenada y inmutable]
tupla = (1,2,3)

# range (rango) [secuencia inmutable de números]
rango = range(0,10)

#------------
# MAPPING TYPE (MAPEO)
#------------

# - dict (diccionario) [Colección no ordenada de pares clave-valor]
diccionario = {
    "nombre": "Joaquin",
    "edad": 24,
    "direccion": "Munzon",
}

#------------
# SET TYPES (CONJUNTO)
#------------

# - set (conjunto) [Colección no ordenada y mutable de elementos ÚNICOS (no permite repetir)]
conjunto = {1,2,3,4}

# - frozenset (conjunto inmutable) [Conjunto Inmutable]
conjunto_inmutable = frozenset({1,2,3,4})

#------------
# BOOLEAN TYPES (BOOLEANO)
#------------

# - boolean [Puede ser verdadero o falso]
booleano = True
booleano2 = False

#------------
# BINARY TYPES (BINAREO)
#------------

# - bytes [Representa una secuencia inmutable de bytes]
bytes_data = b"datos"

# - bytearray (array de bytes) [Una secuencia mutable de bytes]
bytearray_data = bytearray(b"datos")

# - memoryview (vista de memoria) [Permite acceder a la memoria de objetos de bytes sin hacer una copia]
memoria = memoryview(b"datos")

#------------
# NONE/NULL (NULO)
#------------

# - NoneType (nulo) [Representa la ausencia de valor o la no definición]
nulo = None