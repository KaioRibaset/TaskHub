from django.contrib import admin

# Register your models here.
from lista_de_tarefa import models

@admin.register(models.Lista_de_tarefa)
class Lista_de_tarefaAdmin(admin.ModelAdmin):
    list_display = 'id', 'titulo', 'data_de_vencimento','status', 'categoria'   
