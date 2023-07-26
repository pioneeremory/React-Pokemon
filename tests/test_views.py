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
        self.assertEquals(response_body[0]["fields"]["name"], "Pikachu")


    # ensure names are specific to what's going on in the test
    def test_005_update_pokemon_data(self):
        # Theres a couple of differences in the way we send this request through our client.
        # 1. Notice that our client is specifically sending a PUT request to our URL
        # 2. We are no passing a data parameter holding a dictionary that will be passed to the request
        # 3. By default Django send "application/octet-stream" data in tests so we have to specify that
        #    we are sending "application/json" data in content_type
        response = self.client.put(reverse('selected_pokemon', args=['pikachu']), data={
            "level": 25,
            "captured" : True,
            "moves" : [4, 12, 13, 6]
        }, content_type="application/json")
        # This turns the body of our response onto a JSON object
        response_body = json.loads(response.content)
        # updated_pokemon would be the same information we received from Postman
        self.assertEquals(response_body[0]["fields"]["captured"], True)