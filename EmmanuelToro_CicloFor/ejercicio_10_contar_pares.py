contador_pares = 0

for i in range(1, 6):
    numero = int(input(f"Ingresa el número {i}: "))

    if numero % 2 == 0:
        contador_pares += 1

print(f"De los 5 números ingresados, {contador_pares} son PARES.")
