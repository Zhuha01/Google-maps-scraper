from .base_model import Zip, Keyword, Link, Place, Review


class Zip_Caterer(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_caterer'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'


class Keyword_Caterer(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_caterer'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords'


class Link_Caterer(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_caterer'
        verbose_name = 'Link'
        verbose_name_plural = 'Links'


class Place_Caterer(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_caterer'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'


class Review_Caterer(Review):
    def __str__(self):
        return self.text

    class Meta:
        db_table = 'review_caterer'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"