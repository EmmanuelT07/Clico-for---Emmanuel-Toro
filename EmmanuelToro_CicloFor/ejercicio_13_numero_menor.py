menor = float(input("Ingresa el número 1: "))

for i in range(2, 11):
    numero = float(input(f"Ingresa el número {i}: "))

    if numero < menor:
        menor = numero

print(f"El número menor de los 10 ingresados es: {menor}")
