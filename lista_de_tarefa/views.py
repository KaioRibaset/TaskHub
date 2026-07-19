from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from . import models 
from .models import Lista_de_tarefa
from datetime import date
from datetime import datetime
from django.http import JsonResponse

def create_tarefa(request):

    if request.method == "POST":

        titulo = request.POST.get("titulo")
        categoria = request.POST.get("categoria")
        descricao = request.POST.get("descricao")
        prioridade = request.POST.get("prioridade")
        status = request.POST.get("status") == "true"

        data = request.POST.get("data_de_vencimento")

        data_convertida = datetime.strptime(data, "%Y-%m-%d").date()

        if data_convertida < date.today():

            return render(request, "create_tarefa.html", {
                "erro": "A data de vencimento não pode ser anterior à data de hoje.",
                "hoje": date.today().isoformat()
            })

        Lista_de_tarefa.objects.create(
            titulo=titulo,
            data_de_vencimento=data_convertida,
            categoria=categoria,
            descricao=descricao,
            prioridade=prioridade,
            status=status
        )

        return redirect("index_tarefa")

    return render(request, "create_tarefa.html", {
        "hoje": date.today().isoformat()
    })
    

def index_tarefa(request, id=None):

    if id is None:

        lista_de_tarefas = models.Lista_de_tarefa.objects.all()

        titulo = request.GET.get("titulo", "")
        categoria = request.GET.get("categoria", "")
        prioridade = request.GET.get("prioridade", "")
        status = request.GET.get("status", "")

        if titulo:
            lista_de_tarefas = lista_de_tarefas.filter(
                titulo__icontains=titulo
            )

        if categoria:
            lista_de_tarefas = lista_de_tarefas.filter(
                categoria=categoria
            )

        if prioridade:
            lista_de_tarefas = lista_de_tarefas.filter(
                prioridade=prioridade
            )

        if status == "true":
            lista_de_tarefas = lista_de_tarefas.filter(
                status=True
            )

        elif status == "false":
            lista_de_tarefas = lista_de_tarefas.filter(
                status=False
            )

        categorias = (
            models.Lista_de_tarefa.objects
            .values_list("categoria", flat=True)
            .exclude(categoria="")
            .distinct()
            .order_by("categoria")
        )

        return render(request, "index_tarefa.html", {

            "lista_de_tarefas": lista_de_tarefas,

            "categorias": categorias,

            "titulo_filtro": titulo,

            "categoria_filtro": categoria,

            "prioridade_filtro": prioridade,

            "status_filtro": status

        })

    tarefa = get_object_or_404(
        models.Lista_de_tarefa,
        id=id
    )

    return JsonResponse({
        "id": tarefa.id,
        "titulo": tarefa.titulo,
        "descricao": tarefa.descricao,
        "categoria": tarefa.categoria,
        "prioridade": tarefa.prioridade,
        "data_de_vencimento": tarefa.data_de_vencimento.strftime(
            "%d/%m/%Y"
        ),
        "status": (
            "CONCLUÍDO"
            if tarefa.status
            else "EM ANDAMENTO"
        ),
    })

def alterar_status(request, id):
    if request.method == "POST":
        tarefa = get_object_or_404(Lista_de_tarefa, id=id)

        tarefa.status = request.POST.get("status") == "true"
        tarefa.save()

        return JsonResponse({"sucesso": True})

    return JsonResponse({"sucesso": False}, status=400)

def update_tarefa(request, id):

    tarefa = get_object_or_404(Lista_de_tarefa, id=id)

    if request.method == "POST":

        data = request.POST.get("data_de_vencimento")

        data_convertida = datetime.strptime(data, "%Y-%m-%d").date()

        if data_convertida < date.today():

            return render(request, "update_tarefa.html", {
                "tarefa": tarefa,
                "erro": "A data de vencimento não pode ser anterior à data de hoje."
            })

        tarefa.titulo = request.POST.get("titulo")
        tarefa.descricao = request.POST.get("descricao")
        tarefa.categoria = request.POST.get("categoria")
        tarefa.prioridade = request.POST.get("prioridade")
        tarefa.status = request.POST.get("status") == "true"
        tarefa.data_de_vencimento = data_convertida

        tarefa.save()

        return redirect("index_tarefa")

    return render(request, "update_tarefa.html", {
        "tarefa": tarefa
    })

def delete_tarefa(request, id):
    tarefa = get_object_or_404(models.Lista_de_tarefa, id=id)

    tarefa.delete()

    return redirect('index_tarefa')

def calendario(request):
    return render(request, "calendario.html")

from django.http import JsonResponse

def eventos_calendario(request):

    tarefas = Lista_de_tarefa.objects.filter(status=False)

    eventos = []

    for tarefa in tarefas:

        if tarefa.prioridade == "alta":
            cor = "#dc3545"

        elif tarefa.prioridade == "media":
            cor = "#fd7e14"

        else:
            cor = "#198754"

        eventos.append({

            "id": tarefa.id,

            "title": tarefa.titulo,

            "start": tarefa.data_de_vencimento.strftime("%Y-%m-%d"),

            "backgroundColor": cor,

            "borderColor": cor,

            "extendedProps": {

                "categoria": tarefa.categoria,
                "prioridade": tarefa.prioridade,
                "descricao": tarefa.descricao,
                "status": tarefa.status,
                "data": tarefa.data_de_vencimento.strftime("%d/%m/%Y")
            }
        })

    return JsonResponse(eventos, safe=False)
