numero = int(input("Adivina mi número favorito! [Ingresa un entero]: "))

if numero == 42:
    print("Correcto! 42 es mi número favorito!")
elif numero == 41:
    print("Casi! Puede que estés cerca!")
elif numero == 43:
    print("Ay! Te pasaste un poquito de más!")
else:
    print("Mala suerte! ", numero, " no es mi número favorito.")
    print("Inténtalo de nuevo!")