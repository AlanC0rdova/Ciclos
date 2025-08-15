# Programa: Cálculo de pago por cliente de un expendio de naranjas

precio_kilo = float(input("Ingrese el precio por kilo de naranja: "))
total_tienda = 0

for i in range(1, 16):  # 15 clientes
    kilos = float(input(f"Ingrese los kilos comprados por el cliente {i}: "))

    # Calcular pago con o sin descuento
    if kilos > 10:
        pago = kilos * precio_kilo * 0.85  # 15% de descuento
    else:
        pago = kilos * precio_kilo

    print(f"Cliente {i} pagará: ${pago:.2f}")
    total_tienda += pago

print("\nLa tienda percibirá en total: $", round(total_tienda, 2))