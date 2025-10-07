
from load_django import *
from parser_app.models import Link_Veterinary


for item in Link_Veterinary.objects.filter(status='Done').order_by('id'):
    item.status = 'New'
    item.save()