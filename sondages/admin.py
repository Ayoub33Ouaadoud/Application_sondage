from django.contrib import admin
from .models import Question
from django.contrib.auth.models import Group
from django.db.models.signals import post_migrate
from django.apps import apps

def creer_groupes(sender, **kwargs):
    if sender.label == 'auth':
        Group.objects.get_or_create(name='Créateur')

post_migrate.connect(creer_groupes)

admin.site.register(Question)