#alan Cordova
#17 grupos con n cantida de numeros se suman hasta que se escriba s, no se suman grupos

suma = 0
s = 0
n = ""
   
while True:
           n = input("Ingrese un numero sumar 'x' para salir 's para resultados': ")
           if n.lower() == 'x':
               break
           
           elif n.lower() == 's':
              
               print(f"\nLa suma total es: {suma}")
               s += 1  
               suma = 0
               continue
           
           try:
               numero = float(n)
               suma += numero
           except ValueError:
               print("Entrada invalida, por favor ingrese un numero o 'x' para salir")
print(f"\nLa suma total es: {suma}")
       
       
       
       
       
       
 
   

        
   
   
   
    
    


    

    