from .base_model import Zip, Keyword, Link, Place, Review

class Zip_Neurologist(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_neurologist'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'
    
class Keyword_Neurologist(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_neurologist'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords' 

class Link_Neurologist(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_neurologist'
        verbose_name = 'Link'
        verbose_name_plural = 'Links' 

class Place_Neurologist(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_neurologist'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'

class Review_Neurologist(Review):
    def __str__(self):
        return self.text
    
    class Meta:
        db_table = 'review_neurologist'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"