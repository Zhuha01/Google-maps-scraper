from .base_model import Zip, Keyword, Link, Place, Review

class Zip_Dietitian(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_dietitian'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'
    
class Keyword_Dietitian(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_dietitian'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords' 

class Link_Dietitian(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_dietitian'
        verbose_name = 'Link'
        verbose_name_plural = 'Links' 

class Place_Dietitian(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_dietitian'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'

class Review_Dietitian(Review):
    def __str__(self):
        return self.text
    
    class Meta:
        db_table = 'review_dietitian'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"