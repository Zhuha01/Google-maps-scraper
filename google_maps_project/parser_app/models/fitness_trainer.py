from django.db import models
from django.db.models import JSONField
from django.contrib.postgres.fields import ArrayField
from .base_model import Zip, Keyword, Link, Place, Review

from django.utils import timezone

# Architect
# Engineer
# Dentist
# Pharmacist
# Veterinary
# Dietitian
# Nutritionist
# Fitness Trainer
# Chiropractor
# Cardiologist
# Dermatologist
# Neurologist
# Insurance 
# Real Estate 
# Logistics company
# Transportation company
# Lawyer

class Zip_Fitness_Trainer(Zip):

    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_fitness'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'
    

class Keyword_Fitness_Trainer(Keyword):

    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_fitness'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords'


class Link_Fitness_Trainer(Link):


    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_fitness'
        verbose_name = 'Link'
        verbose_name_plural = 'Links'


class Place_Fitness_Trainer(Place):


    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_fitness'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'


class Review_Fitness_Trainer(Review):
    '''Review object'''
    
    # User information
    username = models.CharField(max_length=81920, null=True, blank=True)

    # Review information
    date = models.CharField(max_length=81920, null=True, blank=True)
    text = models.CharField(max_length=81920, null=True, blank=True)
    rating = models.CharField(max_length=81920, null=True, blank=True)

    company_name = models.CharField(max_length=81920, null=True, blank=True)

    # Status
    status = models.CharField(default='New', max_length=100, null=True, blank=True)

    def __str__(self):
        return self.text
    
    class Meta:
        verbose_name = "Review"