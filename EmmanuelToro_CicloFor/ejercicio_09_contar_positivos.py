contador_positivos = 0

for i in range(1, 6):
    numero = float(input(f"Ingresa el número {i}: "))

    if numero > 0:
        contador_positivos += 1

print(f"De los 5 números ingresados, {contador_positivos} son POSITIVOS.")
