from .base_model import Zip, Keyword, Link, Place, Review

class Zip_Real_estate(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_real_estate'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'
    
class Keyword_Real_estate(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_real_estate'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords' 

class Link_Real_estate(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_real_estate'
        verbose_name = 'Link'
        verbose_name_plural = 'Links' 

class Place_Real_estate(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_real_estate'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'

class Review_Real_estate(Review):
    def __str__(self):
        return self.text
    
    class Meta:
        db_table = 'review_real_estate'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"