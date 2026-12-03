from django.urls import path
from . import views

urlpatterns = [
    path("", views.lista_contatos, name="lista_contatos"),
    path("editar/<int:contato_id>/", views.editar_contato, name="editar_contato"),
    path("apagar/<int:contato_id>/", views.apagar_contato, name="apagar_contato"),
]
