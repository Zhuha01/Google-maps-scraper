from .base_model import Zip, Keyword, Link, Place, Review


class Zip_Wash(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_wash'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'


class Keyword_Wash(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_wash'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords'


class Link_Wash(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_wash'
        verbose_name = 'Link'
        verbose_name_plural = 'Links'


class Place_Wash(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_wash'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'


class Review_Wash(Review):
    def __str__(self):
        return self.text

    class Meta:
        db_table = 'review_wash'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"