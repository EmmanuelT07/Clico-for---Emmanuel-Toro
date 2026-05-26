numero = int(input("Ingresa el número para ver su tabla de multiplicar: "))

print(f"Tabla del {numero}")

for i in range(1, 11):
    resultado = numero * i
    print(f"  {numero} x {i:2} = {resultado:3}")
