# Muestra el título del programa
print("===============================\n ANALIZADOR DE TEXTOS OCN PYTHON V1.0 \n===============================")

# Solicita el texto y lo convierte a minúsculas para facilitar la búsqueda
texto = input("Ingrese el texto a analizar:\n>")
texto_minusculas = texto.lower()

# Solicita las tres letras que se desean buscar
print("Ahora ingresa 3 letras individuales para buscarlas en tu texto:")
letra1 = input("Ingrese la primera letra:\n>")
letra2 = input("Ingrese la segunda letra:\n>")
letra3 = input("Ingrese la tercera letra:\n>")

# Cuenta las apariciones de cada letra mediante count()
cantidad_letra1 = texto_minusculas.count(letra1)
cantidad_letra2 = texto_minusculas.count(letra2)
cantidad_letra3 = texto_minusculas.count(letra3)

# Divide el texto en una lista de palabras y cuenta sus elementos
lista_palabras = texto.split()
cantidad_palabras = len(lista_palabras)

# Obtiene el primer y último carácter mediante sus índices
primer_letra = texto[0]
ultima_letra = texto[-1]

# Extrae los primeros 15 caracteres mediante slicing
vista_previa = texto[0:15]

# Invierte el orden de los caracteres del texto
texto_invertido = texto[::-1]

# Comprueba si "python" está presente y almacena un valor booleano
contiene_python = "python" in texto_minusculas

# Muestra los resultados del análisis mediante f-strings
print("============================\n RESULTADOS DEL ANALISIS:\n ============================\n")
print(f"Cantidad de palabras en el texto: {cantidad_palabras}")
print(f"Cantidad de veces que aparece la letra '{letra1}': {cantidad_letra1}")
print(f"Cantidad de veces que aparece la letra '{letra2}': {cantidad_letra2}")
print(f"Cantidad de veces que aparece la letra '{letra3}': {cantidad_letra3}")
print(f"Primera letra del texto: '{primer_letra}'")
print(f"Última letra del texto: '{ultima_letra}'")
print(f"Vista previa del texto (primeros 15 caracteres): '{vista_previa}'")
print(f"Texto invertido: '{texto_invertido}'")

# Utiliza una condición para informar si se encontró "python"
if contiene_python:
    print("El texto contiene la palabra 'python'.")
else:
    print("El texto NO contiene la palabra 'python'.")