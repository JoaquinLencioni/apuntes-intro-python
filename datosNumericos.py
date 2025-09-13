x = 1 # int
y = 2.8 # float
z = 2j # complex (puede tener una ecuación)

# CASTEO ENTRE NÚMEROS (Un número complejo no es capaz de pasarse a un int o float)

x = 5 
y = float(x)

print(y)
print(type(y))

# RANGOS DE ALEATORIEDAD 

import random

x = random.randrange(1,10) # en esta caso el 10 no esta incluido, sería del 1 al 9

print(x)

import random 

y = random.random() # Te trae un número entre o y 1, flotante
print(y)
print(type(y))

import random 

z = random.randint(1,10) # Te trae un número int, entre lo que vos te pide, y lo que lo diferencia del randrange es que en este casi si te tomaría el 10 (número que pones)
print(z)
print(type(z))



