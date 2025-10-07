from .base_model import Zip, Keyword, Link, Place, Review


class Zip_Casino(Zip):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'zip_casino'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zips'


class Keyword_Casino(Keyword):
    def __str__(self):
        return self.category

    class Meta:
        db_table = 'keyword_casino'
        verbose_name = 'Keyword'
        verbose_name_plural = 'Keywords'


class Link_Casino(Link):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'link_casino'
        verbose_name = 'Link'
        verbose_name_plural = 'Links'


class Place_Casino(Place):
    def __str__(self):
        return self.name

    class Meta:
        db_table = 'place_casino'
        verbose_name = 'Place'
        verbose_name_plural = 'Places'


class Review_Casino(Review):
    def __str__(self):
        return self.text

    class Meta:
        db_table = 'review_casino'
        verbose_name = "Review"
        verbose_name_plural = "Reviews"