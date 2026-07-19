from django.contrib import admin
from django.urls import path, include
from lista_de_tarefa import views

urlpatterns = [
    path('', views.index_tarefa, name='index_tarefa'),
    path('create_tarefa/', views.create_tarefa, name='create_tarefa'),
    path('tarefa/<int:id>/', views.index_tarefa, name='show_tarefa'),
    path('tarefa/<int:id>/status/', views.alterar_status, name='alterar_status'),
    path('update_tarefa/<int:id>/',views.update_tarefa,name='update_tarefa'),
    path('delete_tarefa/<int:id>/',views.delete_tarefa,name='delete_tarefa'),
    path("calendario/", views.calendario, name="calendario"),
    path("eventos/", views.eventos_calendario, name="eventos_calendario"),
]