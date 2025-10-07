from .base_model import Zip, Keyword, Link, Place, Review


class Zip_Phone(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_phone'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'


class Keyword_Phone(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_phone'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords'


class Link_Phone(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_phone'
        verbose_name = 'Link'
        verbose_name_plural = 'Links'


class Place_Phone(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_phone'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'


class Review_Phone(Review):
    def __str__(self):
        return self.text

    class Meta:
        db_table = 'review_phone'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"