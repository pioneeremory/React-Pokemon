# We will import the following to read and return JSON data more efficiently
from rest_framework.views import APIView, Response

# We want to bring in our model
from .models import Pokemon

# We will also want to get Move to ensure we can grab those instances from the db
from move_app.models import Move

# We will utilize serializer to turn our QuerySets into a binary string
from django.core.serializers import serialize

# Json.loads will turn binary strings into JSON data
import json

# Create your views here.
class AllPokemon(APIView):
    # Establish the method that will trigger this behavior
    def get(self, request):
        # Grab all Pokemon existing within our database in a
        # specific order to keep consistency. In this case
        # we will order our data by name in aphabetical order
        pokemon = Pokemon.objects.order_by("name")
        # we can't send back query sets as a valid JSON response
        # so we will utilize Django's built in serialize function
        # to turn our query set into a binary string
        serialized_pokemon = serialize("json", pokemon)
        # Now we can use the python json.loads function to turn
        # our binary string into a workable json format
        json_pokemon = json.loads(serialized_pokemon)
        # currently moves is a list of ints but we want the actual pokemon instances
        for pokemon in json_pokemon:
            # query the database to grab a list of move instances
            move_data = Move.objects.filter(id__in=pokemon["fields"]["moves"])
            # assign it to the original pokemon moves as serialized data
            pokemon["fields"]["moves"] = json.loads(serialize("json", move_data))
        return Response(json_pokemon)