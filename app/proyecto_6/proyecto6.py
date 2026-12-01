# Importa el módulo para generar números aleatorios
import random

# Muestra el título y las instrucciones del juego
print("===============================\n ADIVINA EL NUMERO SECRETO v1.0\n===============================\n")
print("Adivina un número secreto entre 1 y 100. Tienes 8 intentos para adivinarlo.\n")

# Solicita el nombre del jugador y genera el número secreto
nombre_jugador = input("Escribe tu nombre y presiona ENTER para continuar: ")
numero_secreto = random.randint(1, 100)
print(numero_secreto)

# Inicializa las variables de control y el historial de intentos
intentos = 8
intentos_realizados = 0
adivinado = False
hitorial_intentos = []

# Da la bienvenida al jugador
print(f"\n¡Hola {nombre_jugador}! Comencemos el juego.\n")
print("Tienes 8 intentos para adivinar el número secreto. ¡Buena suerte!\n")

# Repite el ciclo mientras queden intentos y no se adivine el número
while intentos_realizados < intentos and not adivinado:

    # Solicita un número entero y valida que esté dentro del rango permitido
    try:
        intento = int(input(f"Intento {intentos_realizados + 1}: Ingresa un número entre 1 y 100: "))
        if intento < 1 or intento > 100:
            print("Por favor, ingresa un número válido entre 1 y 100.")
            continue

    # Captura entradas no válidas y reinicia el ciclo sin consumir intentos
    except ValueError:
        print("Entrada inválida. Por favor, ingresa un número entero.")
        continue

    # Incrementa el contador y registra el intento en el historial
    intentos_realizados += 1
    hitorial_intentos.append(intento)

    # Compara el intento con el número secreto y proporciona pistas
    if intento < numero_secreto:
        print("El número secreto es mayor. Intenta de nuevo.\n")
    elif intento > numero_secreto:
        print("El número secreto es menor. Intenta de nuevo.\n")

    # Finaliza el juego cuando el jugador adivina el número
    else:
        adivinado = True
        print(f"¡Felicidades {nombre_jugador}! Has adivinado el número secreto {numero_secreto} en {intentos_realizados} intentos.\n")