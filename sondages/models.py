from django.contrib.auth.models import User, Group
from django.db import models

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField()
    createur = models.ForeignKey(User, on_delete=models.CASCADE)

class Choix(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choix_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

class ProfilUtilisateur(models.Model):
    utilisateur = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=[('Votant', 'Votant'), ('Créateur', 'Créateur'), ('Administrateur', 'Administrateur')], default='Votant')

    def __str__(self):
        return f"{self.utilisateur.username} - {self.role}"