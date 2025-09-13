# Se puede utilizar ("") ('') ("""""") La diferencia entra lñas dos primeras y la última es que, con las triples se puede hacer saltos de líneas

a = "Hola Mundo"
b = 'Hola Mundo'
c = """
Hola Mundo
"""

# INDICE --> Indica el lugar o posición donde esta un elemento en una estructura o grupo 

txt = "Hola Munddo"
print(txt[0])

# LENGHT --> Podemos ver la cantidad de caracteres ( se cuenta los espacios y los saltos de línea)

txt = "Hola Mundo"
int = len(txt)
print(int)

# IN --> Bu
# scar una palabra en un texto (se fija en los acentos y mayus ya que es Case Sensitive) tambien podemos preguntar si no está en el texto (NOT IN)

txt = "Hola, cómo estás? Mi nombre es Joaquin"
print("Joaquin" in txt)

# SLICING --> Para agarrar una parte del texto (se pone desde un caracter hasta (:) un caracter no incluído)

txt = "Seguimos trabajando con Strings"
print(txt[9:19])

# LOWERCASE --> Para pasar un texto de Mayúsculas o Minúsuclas

txt = "HOLA COMO ESTAS?"
print(txt.lower())

# UPPERCASE --> Al reves de lo de arriba

txt = "hola cómo estás?"
print(txt.upper())

# STRIP --> retirar espacio innecesarios dentro del texto

txt = '      Hola, cómo estás?       '
textoImportante = "clave "

txtCorregido = txt.strip()
txtCorregido2 = textoImportante.strip()

print(txtCorregido)

# CONCATENACIÓN (no se puede concatenar entre dos tipos de datos distintos normalmernte)

a = 'Hola'
b = 'Mundo'
c = a + ' ' + b

print(c)

horas = 10
clases = 60
txt = 'El contenido del curso va a durar: {} horas y tendrá {} clases'

print(txt.format(horas, clases))

# ESCAPE DE CARACTERES - Dentro de las comillas dobles no puedo poner comillas dobles, si simples, o al reves, pero hay una forma con la barra invertida
# \n - nos sirve para ser saltos de línea en Strings con double o single quote

txt = "La mejor serie que vi en mi vida es 'GAME OF THRONES'"
print(txt)

# MÉTODOS DE CADENAS DE CARACTERES (archivo en carpeta Drive), aca solo vamos a ver algúnos

# capitalize() - convierte el primer caracter a Mayus. 

txt = "este texto esta todo en minúscula"
print(txt.capitalize())

# title() - convierte el primer caracter de cada palabra en Mayus. 

txt = "este texto esta todo en minúscula"
print(txt.title())

# center() - devuelve una cadena centrada

word = "centrado"
print(word.center(20))

# find() - busca un valor especificado en la cadena y devuelve la posición donde se encontró (recordemos que se arranca a contar desde el Indice 0)

txt = "Hola, cómo estás? Me llamo Joaquin"
print(txt.find("Joaquin"))
