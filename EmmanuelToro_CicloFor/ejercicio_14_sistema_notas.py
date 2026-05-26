suma_notas = 0

print("=== SISTEMA DE NOTAS ===\n")

for i in range(1, 6):
    nota = float(input(f"Ingresa la nota {i} (0.0 - 5.0): "))
    suma_notas += nota

promedio = suma_notas / 5

print(f"{'='*30}")
print(f"  Suma de notas:  {suma_notas:.2f}")
print(f"  Promedio final: {promedio:.2f}")
print(f"{'='*30}")

if promedio >= 3.0:
    print(f"  Resultado: ¡APROBÓ!")
else:
    print(f"  Resultado: NO APROBÓ")

print(f"{'='*30}")
