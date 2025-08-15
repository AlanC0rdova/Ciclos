# Programa: Tabla de altura de una pelota
# Tema: uso de try-except (manejo de errores)

print("=== Cálculo de altura de una pelota ===")

try:
    # Solicitar datos al usuario
    Vo = float(input("Ingrese la velocidad inicial (m/s): "))
    t_max = int(input("Ingrese el tiempo máximo en segundos: "))

    print("\nTabla de altura de la pelota")
    print("t\t h(t)")
    print("-" * 20)

    # Calcular para t desde 1 hasta t_max
    for t in range(1, t_max + 1):
        h = Vo * t - 5 * (t ** 2)
        print(f"{t}\t {h:.2f}")  # .2f para mostrar 2 decimales

except ValueError:
    print("Error: Debe ingresar un número válido.")