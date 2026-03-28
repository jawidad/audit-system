from django.db import models
from django.contrib.auth.models import User

# Filière
class Filiere(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom


# groupe
class Groupe(models.Model):
    nom = models.CharField(max_length=100)
    filiere = models.ForeignKey(Filiere, on_delete=models.CASCADE)

    def __str__(self):
        return self.nom

# formateur

from django.contrib.auth.models import User

class Formateur(models.Model):
    nom = models.CharField(max_length=100)
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.nom

# 🔹 Module
class Module(models.Model):
    nom = models.CharField(max_length=200)
    groupe = models.ForeignKey(Groupe, on_delete=models.CASCADE)
    formateur = models.ForeignKey(Formateur, on_delete=models.CASCADE)

    def __str__(self):
        return self.nom


# Relation Auditeur → Formateur
class AuditeurFormateur(models.Model):
    auditeur = models.ForeignKey(User, on_delete=models.CASCADE)
    formateur = models.ForeignKey(Formateur, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.auditeur} -> {self.formateur}"


# Audit
class Audit(models.Model):

    TYPE_CHOICES = [
        ('CC', 'CC'),
        ('EFM', 'EFM')
    ]

    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    auditeur = models.ForeignKey(User, on_delete=models.CASCADE)
    type_exam = models.CharField(max_length=10, choices=TYPE_CHOICES)

    copies = models.IntegerField(null=True, blank=True)
    stagiaires = models.IntegerField(default=0)
    liste = models.BooleanField(default=False)
    enonce = models.BooleanField(default=False)
    bareme = models.IntegerField(default=20)
    remarque = models.TextField(blank=True)

    statut = models.CharField(max_length=20, default="A faire")
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.module} - {self.auditeur}"