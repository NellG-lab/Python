# Muestra el título del sistema
print("=======================================\n SYSTEMA DE EVALUACIÓN CREDITICIA v1.0\n=======================================\n")

# Solicita los datos personales y financieros del solicitante
nombre = input("Escribe tu nombre completo y presiona ENTER para continuar: ")
edad = int(input("Escribe tu edad y presiona ENTER para continuar: "))
ingresos = float(input("Escribe tu salario mensual y presiona ENTER para continuar: "))
puntaje = int(input("Escribe tu puntaje crediticio (entre 0 y 1000) y presiona ENTER para continuar: "))

# Elimina espacios y convierte la respuesta a minúsculas
mora = dueda_mora = input("Especifica si tienes deudas en mora activas (si/no):").strip().lower()

# Almacena un valor booleano según la existencia de deudas en mora
tiene_mora = (mora == "si")

print("\nAnalizando perfil de riesgo...\n")
print("==============================")

# Rechaza la solicitud si es menor de edad o tiene deudas en mora
if edad < 18 or tiene_mora:
    print(f"Estado: Rechazado")
    print(f"Solicitante: {nombre}")

    # Identifica los motivos específicos del rechazo
    if edad < 18:
        print(f"Motivo: Menor de edad")
    if tiene_mora:
        print(f"Motivo: Deudas en mora activas")

# Evalúa los requisitos para una aprobación preferencial
elif ingresos >2500 and puntaje >= 750 and not tiene_mora:

    # Calcula un cupo equivalente a cuatro salarios mensuales
    cupo_aprobado = ingresos * 4
    print(f"Estado: Aprobado")
    print(f"Solicitante: {nombre}")
    print(f"Cupo de crédito aprobado: ${cupo_aprobado:.2f}")
    print("Beneficio tasa preferencial sin necesidad de codeudor")

# Evalúa los requisitos para una aprobación condicionada
elif ingresos >=1500 and puntaje >=600:

    # Calcula un cupo equivalente a dos salarios mensuales
    cupo_condicionado = ingresos * 2
    print("Estado: Aprobado con condiciones")
    print(f"Solicitante: {nombre}")
    print(f"Cupo de crédito aprobado: ${cupo_condicionado:.2f}")
    print("Requisito: Debe presentar codeudor con ingresos demostrables")

# Rechaza la solicitud si no cumple los requisitos anteriores
else:
    print(f"Estado: Rechazado")
    print(f"Solicitante: {nombre}")
    print("Motivo: No cumple con los requisitos mínimos de ingresos y puntaje crediticio")