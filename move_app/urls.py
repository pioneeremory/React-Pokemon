from django.urls import path
# Explicit imports
from .views import AllMoves
# Remember all urls are prefaced by http://localhost:8000/api/v1/pokemon/
urlpatterns = [
    # Currently only takes GET requests
    path('', AllMoves.as_view(), name='all_moves')
]