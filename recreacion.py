import random

print("🎮 Bienvenido a Piedra, Papel o Tijera 🎮")
print("Elige una opción:")
print("1 - Piedra")
print("2 - Papel")
print("3 - Tijera")

# Entrada del jugador
jugador = int(input("Ingresa tu opción (1-3): "))

# Validar entrada
if jugador < 1 or jugador > 3:
    print("Opción no válida. Debes elegir 1, 2 o 3.")
else:
    # La computadora elige al azar
    computadora = random.randint(1, 3)

    # Mostrar elección de cada uno
    opciones = {1: "Piedra", 2: "Papel", 3: "Tijera"}
    print(f"Tú elegiste: {opciones[jugador]}")
    print(f"La computadora eligió: {opciones[computadora]}")

    # Condicionales para decidir el resultado
    if jugador == computadora:
        print("¡Empate! 😐")
    elif (jugador == 1 and computadora == 3) or \
         (jugador == 2 and computadora == 1) or \
         (jugador == 3 and computadora == 2):
        print("¡Ganaste! 🎉")
    else:
        print("Perdiste 😢")
