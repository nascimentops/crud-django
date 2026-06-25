from django.db import models

# Create your models here.
class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(null=True, blank=True)
    autor = models.CharField(max_length=200)
    ano = models.IntegerField()