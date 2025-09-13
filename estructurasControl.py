# Es un bloque de código que permite controlar el flujo de ejecución de un programa, determinan qué instrucciones se ejecutarán y en qué orden, basandose en condiciones. Existen 3 características

# Estructuras de Desición (condicionales) --> permiten ejecutar cierto bloque de código si se cumple una condición, de lo contrario, se ejecuta otro bloque (if, elif, else)

x = 8 - 10

if x > 0:
    print("x es positivo")
elif x < 0:
    print("x es negativo")
else:
    print("x es igual a 0")

visa = False
pasaporte = True

if visa and pasaporte:
    print("podes ingresar al pais de destino")
elif pasaporte and not visa:
    print("podes ingresar a los paises que no requieren visa")
else:
    print("debes conseguir la documentación!")


# Bucles (loops) --> Permiten ejecutar un bloque de código repetidamente mientras se cumpla una condición o hasta que una condición se vuelva falsa (while, for)
# While (mientras...se cumpla una condición)

contador = 0
limite = 5
sumatoria = 0

while contador <= limite:
    sumatoria += contador
    contador += 1

print("La suma de los números hasta:", limite, "es:", sumatoria)

# For (dentro de for podemos hacer una estructura if)

for i in range(1,11,2): # en este caso le estoy diciendo que vaya del 1 al 10, de dos en dos
    print(i)

# Estructuras de control de excepciones --> Permiten manejar errores y excepciones en un código, controlando como se manejan los errores cuando ocurren (try, except, finally (es opcional y se ejecuta siempre))

a1 = 10 
b1= 0

try: # Intenta hacer algo 
    resultado = a1/b1
    print(resultado)
except ZeroDivisionError: # Si tiene un error lo maneja
    print("no se puede dividir por cero")
finally: # Se ejecuta siempre (se utiliza para limpiar variables)
    resultado = 0

print(resultado)

# Palabras Clave para control de flujo --> forman parte del conjunto de herramientas que Python proporciona para controlar el flujo de ejecución y la lógica del programa (break, continue, pass)
# Break 

contador = 0 

while contador < 10:
    print(contador)
    if contador == 5:
        break # Sale del bucle
    contador += 1

# Continue 

contador = 0 

while contador < 5:
    print(contador)
    contador += 1
    if contador == 3:
        continue # Salta

    print("imprimir por cada vuelta")

print(contador)

for i in range(10):
    if i % 2 == 0:
        continue
    print(i)
    
# Pass 

edad = 19

if edad > 18:
    print("Puedes ingresar")
elif edad == 18: 
    pass # Cuando no tenemos que poner aun, asi no se rompe la estructura de código
else:
    print("No tienes edad")


 
