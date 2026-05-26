mayor = float(input("Ingresa el número 1: "))

for i in range(2, 11):
    numero = float(input(f"Ingresa el número {i}: "))

    if numero > mayor:
        mayor = numero

print(f"El número MAYOR de los 10 ingresados es: {mayor}")
