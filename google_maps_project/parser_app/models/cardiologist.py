from .base_model import Zip, Keyword, Link, Place, Review

class Zip_Cardiologist(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_cardiologist'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'
    
class Keyword_Cardiologist(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_cardiologist'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords' 

class Link_Cardiologist(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_cardiologist'
        verbose_name = 'Link'
        verbose_name_plural = 'Links' 

class Place_Cardiologist(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_cardiologist'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'

class Review_Cardiologist(Review):
    def __str__(self):
        return self.text
    
    class Meta:
        db_table = 'review_cardiologist'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"