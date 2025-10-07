from .base_model import Zip, Keyword, Link, Place, Review

class Zip_Veterinary(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_veterinary'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'
    
class Keyword_Veterinary(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_veterinary'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords' 

class Link_Veterinary(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_veterinary'
        verbose_name = 'Link'
        verbose_name_plural = 'Links' 

class Place_Veterinary(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_veterinary'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'

class Review_Veterinary(Review):
    def __str__(self):
        return self.text
    
    class Meta:
        db_table = 'review_veterinary'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"