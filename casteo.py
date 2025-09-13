
# CASTEO
# Es cambiar el tipo de dato de uno a otro. ¿Cómo se hace? Se utiliza el tipoDeDato("El dato Original")
# Con la palabra type podemos saber que tipo de dato es el que estamos manejando

# Texto (str)
variable1 = "texto" 
variable2 = "1234"
variable3 = "Hola123"

# Numéricas (int, float, complex)
variable4 = 10
variable5 = 2.5
variable6 = 1j

# Casteo de str a int
variableCasteada = int(variable2)

print(type(variable1)) # <class 'str'>
print(type(variableCasteada)) # <class 'str'>
print(type(variable3)) # <class 'str'>
print(type(variable4)) # <class 'int'>
print(type(variable5)) # <class 'float'>
print(type(variable6)) # <class 'complex'>

