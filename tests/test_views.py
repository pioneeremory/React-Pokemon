from django.test import TestCase, Client
from django.urls import reverse
import json
from move_app.models import Move
from pokemon_app.models import Pokemon 


class Test_views(TestCase):

    # We will need a client for every test, instead of re-writing  this
    # instance we can use the set up method to access the client on every
    # test by prepending it with self
    def setUp(self):
        Pokemon(name="Pikachu", description = 'Only the best electric type pokemon in the show but NOT in the games', captured=False).save()
        Pokemon(name='ch4r1z4 rd', description = 'Looks like a Dragon has wings, breathes fire.. but is not a dragon', captured=False).save()
        

    def test_001_get_all_pokemon(self):
        # client sends a get request to a url path by url name
        response = self.client.get(reverse('all_pokemon'))
        response_body =json.loads(response.content)
        self.assertEquals(len(response_body), 2)

    def test_002_get_a_pokemon(self):
        # client sends a get request to a url path by url name.
        response = self.client.get(reverse('selected_pokemon', args=['pikachu']))
        # since our URL has an integrated parameter, we can pass it's value through args
        response_body = json.loads(response.content)
        self.assertEquals(response_body["fields"]["name"], "Pikachu")


    # REPEAT THE PROCESS FOR THE MOVE_APP