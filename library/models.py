from django.db import models
from django.utils import timezone

class Author(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nome do Autor")
    
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autores"

class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Título")
    author = models.ForeignKey('Author', on_delete=models.CASCADE, verbose_name="Autor")
    isbn = models.CharField(max_length=13, unique=True, verbose_name="ISBN")
    publication_date = models.DateField(verbose_name="Data de Publicação")
    available_copies = models.IntegerField(default=1, verbose_name="Cópias Disponíveis")
    total_copies = models.IntegerField(default=1, verbose_name="Total de Cópias")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Livro"
        verbose_name_plural = "Livros"

class Member(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nome do Membro")
    email = models.EmailField(unique=True, verbose_name="Email")
    registration_date = models.DateField(default=timezone.now, verbose_name="Data de Registro")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Membro"
        verbose_name_plural = "Membros"

class Loan(models.Model):
    book = models.ForeignKey('Book', on_delete=models.CASCADE, verbose_name="Livro")
    member = models.ForeignKey('Member', on_delete=models.CASCADE, verbose_name="Membro")
    loan_date = models.DateField(default=timezone.now, verbose_name="Data de Empréstimo")
    due_date = models.DateField(verbose_name="Data de Devolução Prevista")
    return_date = models.DateField(null=True, blank=True, verbose_name="Data de Devolução Real")

    def __str__(self):
        return f"{self.book.title} emprestado para {self.member.name}"

    class Meta:
        verbose_name = "Empréstimo"
        verbose_name_plural = "Empréstimos"
