from pokemon import Pokemon

import random

pikachu = Pokemon(
    "Pikachu",
    "Eléctrico",
    100,
    {
        "Impactrueno": {"danho": 25, "pp": 15},
        "Placaje": {"danho": 10, "pp": 35}
    }
)

charmander = Pokemon(
    "Charmander",
    "Fuego",
    90,
    {
        "Ascuas": {"danho": 20, "pp": 25},
        "Arañazo": {"danho": 12, "pp": 35}
    }
)


# pelea aleatoria hasta que alguno se debilite
pikachu.mostrar_estado()
charmander.mostrar_estado()

for i in range(100):
    print(f"--> ronda {i+1}")
    # ataque que usara cada pokemon
    ataque1 = random.choice(list(pikachu.ataques.keys()))
    ataque2 = random.choice(list(charmander.ataques.keys()))
    # elegir quien ataca primero
    if random.choice([1,2]) == 1:
       pikachu.atacar(charmander,ataque1)
       if charmander.vida_actual == 0: break
       charmander.atacar(pikachu,ataque2)
       if pikachu.vida_actual == 0: break
    else:
       charmander.atacar(pikachu,ataque2)
       if pikachu.vida_actual == 0: break
       pikachu.atacar(charmander,ataque1)
       if charmander.vida_actual == 0: break
    print("")
print("")

if charmander.vida_actual == 0:
   pikachu.ganar_experiencia(120)
   pikachu.mostrar_estado()

if pikachu.vida_actual == 0:
   charmander.ganar_experiencia(120)
   charmander.mostrar_estado()


