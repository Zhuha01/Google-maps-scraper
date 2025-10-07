from .base_model import Zip, Keyword, Link, Place, Review


class Zip_Rental(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_rental'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'


class Keyword_Rental(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_rental'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords'


class Link_Rental(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_rental'
        verbose_name = 'Link'
        verbose_name_plural = 'Links'


class Place_Rental(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_rental'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'


class Review_Rental(Review):
    def __str__(self):
        return self.text

    class Meta:
        db_table = 'review_rental'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"