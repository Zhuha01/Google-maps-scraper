from .base_model import Zip, Keyword, Link, Place, Review


class Zip_Carpet_Cleaning(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_carpet_cleaning'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'


class Keyword_Carpet_Cleaning(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_carpet_cleaning'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords'


class Link_Carpet_Cleaning(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_carpet_cleaning'
        verbose_name = 'Link'
        verbose_name_plural = 'Links'


class Place_Carpet_Cleaning(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_carpet_cleaning'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'


class Review_Carpet_Cleaning(Review):
    def __str__(self):
        return self.text

    class Meta:
        db_table = 'review_carpet_cleaning'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"