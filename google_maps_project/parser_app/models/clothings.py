from .base_model import Zip, Keyword, Link, Place, Review


class Zip_Clothings(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_clothings'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'


class Keyword_Clothings(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_clothings'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords'


class Link_Clothings(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_clothings'
        verbose_name = 'Link'
        verbose_name_plural = 'Links'


class Place_Clothings(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_clothings'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'


class Review_Clothings(Review):
    def __str__(self):
        return self.text

    class Meta:
        db_table = 'review_clothings'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"