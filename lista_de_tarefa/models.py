from django.db import models

# Create your models here.
class Lista_de_tarefa(models.Model):
    titulo = models.CharField(max_length=255)
    data_de_vencimento = models.DateField()
    status = models.BooleanField() 
    categoria = models.CharField(max_length=255)
    descricao = models.CharField(max_length=3000)

 
    
    class Prioridade(models.TextChoices):
        ALTA = "alta", "Alta"
        MEDIA = "media", "Média"
        BAIXA = "baixa", "Baixa"

    prioridade = models.CharField(
        max_length=10,
        choices=Prioridade.choices,
        default=Prioridade.MEDIA
    ) 

    