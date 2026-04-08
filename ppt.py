nombre1 = input("¿Como se llama el jugador 1?: ")
nombre2 = input("¿Como se llama el jugador 2?: ")

entrada1 = input("Hola " + nombre1 + " ,escoge piedra, papel o tijera: ")
entrada2 = input("Hola " + nombre2 + " ,escoge piedra, papel o tijera: ")

jugador1 = entrada1.lower()
jugador2 = entrada2.lower()

piedragana = (jugador1 == "piedra" and jugador2 == "tijera")
tijeragana = (jugador1 == "tijera" and jugador2 == "papel")
papelgana = (jugador1 == "papel" and jugador2 == "piedra")

if jugador1 == jugador2:
    print("¡Hay un empate!")
elif piedragana or tijeragana or papelgana:
    print("Ha ganado ", nombre1)
else:
    print("Ha ganado ", nombre2)

