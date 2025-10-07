from .base_model import Zip, Keyword, Link, Place, Review

class Zip_Insurance(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_insurance'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'
    
class Keyword_Insurance(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_insurance'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords' 

class Link_Insurance(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_insurance'
        verbose_name = 'Link'
        verbose_name_plural = 'Links' 

class Place_Insurance(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_insurance'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'

class Review_Insurance(Review):
    def __str__(self):
        return self.text
    
    class Meta:
        db_table = 'review_insurance'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"