suma = 0

for i in range(1, 6):
    numero = float(input(f"Ingresa el número {i}: "))
    suma += numero

promedio = suma / 5

print(f"Suma total:  {suma:.2f}")
print(f"Promedio:    {promedio:.2f}")
