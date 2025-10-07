import re
from load_django import *
from parser_app.models.clothings import Place_Clothings as PLACE_TABLE

pattern = r"[{}\[\]'\" ]"  # удаляет фигурные и квадратные скобки, кавычки и пробелы

for item in PLACE_TABLE.objects.all().order_by('id'):
    item.email = re.sub(pattern, '', item.email or '') or None
    item.instagram = re.sub(pattern, '', item.instagram or '') or None
    item.facebook = re.sub(pattern, '', item.facebook or '') or None
    item.twitter = re.sub(pattern, '', item.twitter or '') or None
    item.linkedin = re.sub(pattern, '', item.linkedin or '') or None
    item.youtube = re.sub(pattern, '', item.youtube or '') or None

    print(item.instagram, item.facebook, item.twitter, item.linkedin, item.youtube)

    item.save()