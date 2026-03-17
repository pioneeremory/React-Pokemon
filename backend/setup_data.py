# exec(open("./setup_data.py").read())

from move_app.models import Move
from pokemon_app.models import Pokemon

# ----- CREATE MOVES -----

psychic = Move(name='Psychic')
psychic.save()

flamethrower = Move(name='Flamethrower')
flamethrower.save()

thunderbolt = Move(name='Thunderbolt')
thunderbolt.save()

surf = Move(name='Surf')
surf.save()

vine_whip = Move(name='Vine Whip')
vine_whip.save()


# ----- CREATE POKEMON -----

charizard = Pokemon(
    name='Charizard',
    level=25,
    date_encountered="2007-04-07",
    captured=True
)
charizard.save()

pikachu = Pokemon(
    name='Pikachu',
    level=12,
    date_encountered="2008-05-01",
    captured=True
)
pikachu.save()

bulbasaur = Pokemon(
    name='Bulbasaur',
    level=8,
    date_encountered="2009-06-10",
    captured=False
)
bulbasaur.save()

squirtle = Pokemon(
    name='Squirtle',
    level=10,
    date_encountered="2010-07-15",
    captured=True
)
squirtle.save()

mewtwo = Pokemon(
    name='Mewtwo',
    level=70,
    date_encountered="2012-09-21",
    captured=False
)
mewtwo.save()


# ----- ADD MOVES TO POKEMON -----

charizard.moves.add(flamethrower)
charizard.moves.add(psychic)

pikachu.moves.add(thunderbolt)

bulbasaur.moves.add(vine_whip)

squirtle.moves.add(surf)

mewtwo.moves.add(psychic)