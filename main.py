
import random
items = ["piedra" , "papel", "tijera"]
computadora = random.choice(items)
usuario = input(" elegi piedra , papel o tijera: ").lower()
print("eleccion de la computadora: " , computadora)

import random
items = ["piedra" , "papel", "tijera"]
computadora = random.choice(items)
usuario = input(" elegi piedra , papel o tijera: ").lower()
print("eleccion de la computadora: " , computadora)


if usuario == computadora:
    print("empate")
elif usuario == "piedra" and computadora == "tijera":
    print("gana el usuario")
elif usuario == "papel" and computadora == "tijera":
    print("gana la computadora")
elif usuario == "tijera" and computadora == "papel":
    print("gana el usuario")
else:
    print("gana la computadora")
