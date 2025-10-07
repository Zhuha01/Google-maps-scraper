from .base_model import Zip, Keyword, Link, Place, Review


class Zip_Church(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_church'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'


class Keyword_Church(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_church'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords'


class Link_Church(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_church'
        verbose_name = 'Link'
        verbose_name_plural = 'Links'


class Place_Church(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_church'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'


class Review_Church(Review):
    def __str__(self):
        return self.text

    class Meta:
        db_table = 'review_church'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"