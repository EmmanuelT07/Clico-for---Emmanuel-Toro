total = 0

print("CARRITO DE COMPRAS")
print("="*35)

for i in range(1, 6):
    nombre_producto = input(f"Producto {i} - Nombre: ")
    precio = float(input(f"Producto {i} - Precio: $"))

    total += precio

    print(f"'{nombre_producto}' agregado — ${precio:.2f}")

print(f"{'='*35}")
print(f"  TOTAL A PAGAR:   ${total:.2f}")
print(f"{'='*35}")
