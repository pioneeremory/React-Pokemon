# models has many different methods we will utilize when creating our Models
from django.db import models

# Create your models here.
# models.Model tell Django this is a Model that should be reflected on our database
class Pokemon(models.Model):
    # CharField is a character field and has a default max length of 255 characters
    name = models.CharField(max_length=255)

    # IntegerField will allow only solid numerical values as input
    level = models.IntegerField(default=1)

    # DateField will accept a date in the following format "YYYY-MM-DD"
    date_of_birth = models.DateField()

    #DateTimeField will accept a data, time, and timezone in the following format "YYYY-MM-DD HH:MM[:ss[.uuuuuu]][TZ] format."
    last_time_at_school = models.DateTimeField()

    # DecimalField will take in decimal numbers and you can specify how many decimal places
    # are allowed and/or how many overall digits are allowed.
    daily_allowance = models.DecimalField(decimal_places = 2, max_digits=18)

    # IntegerField will take in whole numbers only but does not care if integer holds a positive or negatice value if you want only positive integers utilize PositiveIntegerField
    year_of_schooling = models.IntegerField()

    # TextField, unlike CharField TextField does not have any maximum character count.
    description = models.TextField()

    # BooleanField will take in boolean values only
    good_pokmon = models.BooleanField()