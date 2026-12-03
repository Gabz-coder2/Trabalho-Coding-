from django.db import models
from django.contrib.auth.models import User


class CategoriaContato(models.Model):
    nome = models.CharField(max_length=50, verbose_name="Nome da Categoria")

    class Meta:
        verbose_name = "Categoria de Contato"
        verbose_name_plural = "Categorias de Contatos"
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Contato(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="contatos",
        verbose_name="Usuário"
    )
    nome = models.CharField(max_length=100, verbose_name="Nome Completo")
    email = models.EmailField(verbose_name="E-mail")
    telefone = models.CharField(max_length=20, verbose_name="Telefone")
    data_nascimento = models.DateField(verbose_name="Data de Nascimento", null=True, blank=True)
    observacao = models.TextField(verbose_name="Observações", null=True, blank=True)
    categoria = models.ForeignKey(
        CategoriaContato,
        on_delete=models.CASCADE,
        related_name="contatos",
        verbose_name="Categoria"
    )
    data_criacao = models.DateTimeField(auto_now_add=True, verbose_name="Data de Criação")

    class Meta:
        verbose_name = "Contato"
        verbose_name_plural = "Contatos"
        ordering = ['nome']

    def __str__(self):
        return self.nome
