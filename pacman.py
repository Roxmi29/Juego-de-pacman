import random

def eat_ghost(power_pellet_active, touching_ghost):
    return power_pellet_active and touching_ghost

def score(touching_power_pellet, touching_dot):
    return touching_power_pellet or touching_dot

def lose(power_pellet_active, touching_ghost):
    return touching_ghost and not power_pellet_active

def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    return has_eaten_all_dots and not lose(power_pellet_active, touching_ghost)


if __name__ == "__main__":
    listo = input("¿Estás listo para jugar Pac-Man? (s/n): ").lower()
    if listo != "s":
        print("Juego cancelado. ¡Hasta la próxima!")
    else:
        print("Bienvenido al simulador de Pac-Man")

        while True:
            ronda = 1
            vidas = 3
            puntos = 0

            while vidas > 0:
                print(f"\n--- Ronda {ronda} --- (Vidas: {vidas}, Puntos: {puntos})")

                acciones = []
                if random.choice([True, False]):
                    acciones.append("cereza")
                if random.choice([True, False]):
                    acciones.append("bola")
                if not acciones:
                    acciones.append("cereza")

                power_pellet_active = False
                touching_ghost = random.choice([True, False])
                has_eaten_all_dots = random.choice([True, False])

                if "cereza" in acciones:
                    print("Pac-Man se comió una cereza y ganó 10 puntos")
                    puntos += 10

                if "bola" in acciones:
                    print("Pac-Man se comió la bola grande y ahora puede devorar fantasmas (+50 puntos)")
                    puntos += 50
                    power_pellet_active = True

                if eat_ghost(power_pellet_active, touching_ghost):
                    print("Fantasma devorado")
                    puntos += 200
                elif lose(power_pellet_active, touching_ghost):
                    print("Pac-Man fue atrapado por un fantasma")
                    vidas -= 1

                if win(has_eaten_all_dots, power_pellet_active, touching_ghost):
                    print("Pac-Man ganó la partida")
                    puntos += 500

                if vidas > 0:
                    continuar = input("\n¿Quieres jugar otra ronda? (s/n): ").lower()
                    if continuar != "s":
                        break

                ronda += 1

            print(f"\nJuego terminado. Puntos totales: {puntos}, Vidas restantes: {vidas}")

            if puntos <= 500:
                print("Nivel alcanzado: Novato")
            elif puntos <= 1500:
                print("Nivel alcanzado: Casual")
            elif puntos <= 3000:
                print("Nivel alcanzado: Profesional")
            else:
                print("Nivel alcanzado: Experto")

            reiniciar = input("\n¿Quieres intentar de nuevo? (s/n): ").lower()
            if reiniciar != "s":
                print("Gracias por jugar, hasta la próxima!")
                break
