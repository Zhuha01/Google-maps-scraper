from django.db import models
from django.contrib.postgres.fields import ArrayField

from django.utils import timezone

class Zip(models.Model):
    category = models.CharField(max_length=250, null=True, blank=True)
    country = models.CharField(max_length=250, null=True, blank=True)
    state = models.CharField(max_length=250, null=True, blank=True)
    city = models.CharField(max_length=250, null=True, blank=True)
    zip_code = models.CharField(max_length=250, null=True, blank=True)

    status = models.CharField(max_length=25, default='New')

    class Meta:
        abstract = True
    
class Keyword(models.Model):
    country = models.CharField(max_length=250, null=True, blank=True)
    state = models.CharField(max_length=250, null=True, blank=True)
    city = models.CharField(max_length=250, null=True, blank=True)
    zip_code = models.CharField(max_length=250, null=True, blank=True)

    category = models.CharField(max_length=250, null=True, blank=True)
    link = models.CharField(max_length=1000)

    status = models.CharField(max_length=25, default='New')

    class Meta:
        abstract = True
        
class Link(models.Model):
    country = models.CharField(max_length=250, null=True, blank=True)
    state = models.CharField(max_length=250, null=True, blank=True)
    city = models.CharField(max_length=250, null=True, blank=True)
    zip_code = models.CharField(max_length=250, null=True, blank=True)

    category = models.CharField(max_length=250, null=True, blank=True)

    name = models.CharField(max_length=250)
    link = models.CharField(max_length=1000, unique=True)
    status = models.CharField(max_length=25, default='New')

    created_at = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        abstract = True

class Place(models.Model):
    category = models.CharField(max_length=250, null=True, blank=True)
    
    name = models.CharField(max_length=250, null=True, blank=True)

    rating = models.CharField(max_length=250, null=True, blank=True)

    num_reviews = models.CharField(max_length=250, null=True, blank=True)

    about = ArrayField(models.TextField(), blank=True, null=True)
    
    full_address = models.CharField(max_length=1000, null=True, blank=True)
    country = models.CharField(max_length=250, null=True, blank=True)
    state = models.CharField(max_length=250, null=True, blank=True)
    zip_code = models.CharField(max_length=250, null=True, blank=True)
    city = models.CharField(max_length=250, null=True, blank=True)
    address = models.CharField(max_length=250, null=True, blank=True)
    located_in = models.CharField(max_length=250, null=True, blank=True)
    lat = models.CharField(max_length=50, null=True, blank=True)
    lng = models.CharField(max_length=50, null=True, blank=True)

    place_type = models.CharField(max_length=250, null=True, blank=True)
    open_hours = models.JSONField(null=True, blank=True)
    open_24_7 = models.CharField(max_length=250, null=True, blank=True)

    phone = models.CharField(max_length=8192, null=True, blank=True)
    website = models.CharField(max_length=2000, null=True, blank=True)
    clear_website = models.CharField(max_length=2000, null=True, blank=True)
    email = models.CharField(max_length=8192, null=True, blank=True)

    facebook = models.CharField(max_length=8192, null=True, blank=True)
    instagram = models.CharField(max_length=8192, null=True, blank=True)
    linkedin = models.CharField(max_length=8192, null=True, blank=True)
    youtube = models.CharField(max_length=8192, null=True, blank=True)
    twitter = models.CharField(max_length=8192, null=True, blank=True)
    
    link = models.CharField(max_length=1000, unique=True)

    status_review = models.CharField(max_length=25, default='New')
    status = models.CharField(max_length=25, default='New')

    created_at = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        abstract = True

class Review(models.Model):    
    # User information
    author = models.CharField(max_length=8192, null=True, blank=True)

    # Review information
    info = models.CharField(max_length=8192, null=True, blank=True)
    date = models.CharField(max_length=8192, null=True, blank=True)
    likes = models.CharField(max_length=8192, null=True, blank=True)
    text = models.CharField(max_length=8192, null=True, blank=True)
    rating = models.CharField(max_length=8192, null=True, blank=True)

    company_name = models.CharField(max_length=8192, null=True, blank=True)
    company_link = models.CharField(max_length=8192, null=True, blank=True)

    images = models.JSONField(null=True, blank=True)

    # Status
    status = models.CharField(default='New', max_length=10, null=True, blank=True)

    class Meta:
        abstract = True