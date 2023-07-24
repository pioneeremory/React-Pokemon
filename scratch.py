# import requests
# from requests_oauthlib import OAuth1

# import pprint

# # only go 2 levels deep, so we get a general idea of the response without having to look at the whole thing
# pp = pprint.PrettyPrinter(indent=2, depth=2)



# # public key and private key
# auth = OAuth1("bd70a54caef64cc69290ef706e7c4648", "2d7f160fd6744a5291b9c30c81cfa4da")
# endpoint = "https://api.thenounproject.com/v2/icon?query=ultraball"

# response = requests.get(endpoint, auth=auth)
# responseJSON = response.json()
# pp.pprint(responseJSON)


from dotenv import load_dotenv
import os

load_dotenv()  # take environment variables from .env.
print(os.environ['apikey'])