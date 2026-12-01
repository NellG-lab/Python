# Muestra el título del programa
print("==================================\n CALCULADORA DEL 13% DE COMISIÓN \n==================================\n")

# Solicita y almacena el nombre del vendedor y el monto de sus ventas
nombre_vendedor = input("Ingresa tu nombre: ")
ventas_texto = input("Ingresa el monto de tus ventas: ")

# Convierte el texto ingresado en un número decimal
ventas_numero = float(ventas_texto)

# Calcula el 13% de comisión sobre las ventas
comision = ventas_numero * 0.13

# Redondea la comisión a tres decimales
comision_final = round(comision, 3)

# Muestra el nombre del vendedor y su comisión mediante un f-string
print(f"¡Hola, {nombre_vendedor}! Tu comisión para este mes es de ${comision_final}")