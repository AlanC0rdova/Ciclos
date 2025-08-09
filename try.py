suma = 0
while True: #ciclo infinito
    entrada = input("ingrese un numero para sumar o 'x' para salir: ")
    if entrada.lower() == 'x': #si la entrada es x se rompe el ciclo
        break

    try:
        numero = float(entrada) #intenta convertir la entrada a numero
        suma += numero #suma el numero a la suma total
    except ValueError:
        print("entrada invalida, por favor ingrese un numero o 'x' para salir")


        
        
        
        print(f"\nla suma total es: {suma}")        
    