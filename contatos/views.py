from datetime import date, datetime
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .models import CategoriaContato, Contato


@login_required
def lista_contatos(request):
    if request.method == "POST":
        nome = request.POST.get("nome", "").strip()
        telefone = request.POST.get("telefone", "").strip()
        email = request.POST.get("email", "").strip()
        observacao = request.POST.get("observacao", "").strip()
        categoria, _ = CategoriaContato.objects.get_or_create(nome="Geral")

        if nome and telefone and email:
            Contato.objects.create(
                usuario=request.user,
                nome=nome,
                email=email,
                telefone=telefone,
                data_nascimento=date(2000, 1, 1),
                observacao=observacao,
                categoria=categoria,
            )
            return redirect("lista_contatos")

    termo = request.GET.get("q", "").strip()
    contatos = Contato.objects.filter(usuario=request.user)

    if termo:
        request.session["ultima_pesquisa"] = termo
        contatos = contatos.filter(
            Q(nome__icontains=termo) | Q(telefone__icontains=termo)
        )

    ultima_pesquisa = request.session.get("ultima_pesquisa", "")
    contatos = contatos.order_by("nome")
    return render(
        request,
        "contatos/lista_contatos.html",
        {
            "contatos": contatos,
            "termo": termo,
            "ultima_pesquisa": ultima_pesquisa,
        },
    )


@login_required
def editar_contato(request, contato_id):
    contato = get_object_or_404(Contato, id=contato_id, usuario=request.user)
    categorias = CategoriaContato.objects.all().order_by("nome")

    if request.method == "POST":
        nome = request.POST.get("nome", "").strip()
        telefone = request.POST.get("telefone", "").strip()
        email = request.POST.get("email", "").strip()
        observacao = request.POST.get("observacao", "").strip()
        data_nascimento_str = request.POST.get("data_nascimento", "").strip()
        categoria_id = request.POST.get("categoria")

        if nome and telefone and email:
            contato.nome = nome
            contato.telefone = telefone
            contato.email = email
            contato.observacao = observacao

            if data_nascimento_str:
                contato.data_nascimento = datetime.strptime(data_nascimento_str, "%Y-%m-%d").date()

            if categoria_id:
                contato.categoria = get_object_or_404(CategoriaContato, id=categoria_id)

            contato.save()
            return redirect("lista_contatos")

    return render(
        request,
        "contatos/editar_contato.html",
        {
            "contato": contato,
            "categorias": categorias,
        },
    )


@login_required
def apagar_contato(request, contato_id):
    if request.method == "POST":
        contato = get_object_or_404(Contato, id=contato_id, usuario=request.user)
        contato.delete()
    return redirect("lista_contatos")
