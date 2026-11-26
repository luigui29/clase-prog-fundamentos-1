numero = 42
ejecutando = True

while ejecutando:
    adivinanza = int(input("Adivina mi número favorito! [Ingresa un entero]: "))
    
    if adivinanza == numero:
        print("Correcto! 42 es mi número favorito!")
        ejecutando = False # Esto causa que el bucle while pare
    elif adivinanza < numero:
        print("Disculpa, es un poco más alto que eso!")
    else:
        print("Ay! Te pasaste un poquito de más!")
else:
    print("[El bucle while se detiene]")

print("[El juego ha terminado]")