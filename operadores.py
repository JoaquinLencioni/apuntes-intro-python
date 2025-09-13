# OPERADORES - son símbolos o conjuntos de símbolos que realizan una operación específica en uno o mas operandos

# TIPOS DE OPERADORES
# Aritmeticos
# + para sumar
# - para restar
# * para multiplicar
# / para dividir (si uso // me devuelve un entero) (floor division)
# % para conseguir el resto (módulo/modulus)
# ** exponenciación

a = 5
b = 4 
c = a // b
d = a % b

print(c)
print(d)

# De Asignación
# =
# += 
# -=
# *=
# /= o //=
# **=

x = 10
sumatorio = 3

x += sumatorio
x += sumatorio
x += sumatorio
x += sumatorio

print(x)

# De comparación - te devuelve booleanos
# No es lo mismo usar el = para asignar que ==
# == nos sirve para comparar igualdad
# ! es la negación
# != nos sirve para comparar diferencias (son distintos?)
# > o >=
# < o <=

y = 5
z = 7

print(y == z)

# Lógicos
# and - nos va a devolver True si y solo si ambas afirmaciones son verdaderas
# or - nos va a devolver True si alguna de las dos afirmaciones es verdadera
# not - nos devolvera lo opuesto al valor que siga

x = 0
boolean = not x == 0 # le pregunto si x es distinto a 0

print(boolean)

# De identidad
# is
# is not

a = 5
b = 5
booleano = a is b

print(booleano)

# De pertenencia
# in
# not in

texto = "Hola, cómo estás?"
print("Hola" in texto)


