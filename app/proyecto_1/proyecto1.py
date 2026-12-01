# Muestra el título y las instrucciones del programa
print("====================================\n Generador de Marcas de tacos v1.0 \n====================================\n")
print("Responde estas dos preguntas con UNA sola palabra para bautizar tu taqueria: \n")

# Solicita y almacena el ingrediente o sabor favorito
palabra1 = input("¿Cuál es tu ingrediente o sabor favorito? \n")

# Solicita y almacena un adjetivo
palabra2 = input("¿Escribe un adjetivo divertido o intenso (ej. Bravo, Loco, Supremo? \n")

# Combina ambas variables mediante un f-string y muestra el resultado
print(f"¡Tu taquería se llama {palabra1} {palabra2}!")