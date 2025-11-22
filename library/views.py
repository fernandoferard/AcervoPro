from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db import transaction
from django.utils import timezone
from .models import Book, Author, Member, Loan

def index(request):
    """View para a página inicial da biblioteca."""
    # Exemplo de interação com o banco de dados para a página inicial
    num_books = Book.objects.all().count()
    num_members = Member.objects.all().count()
    num_loans = Loan.objects.filter(return_date__isnull=True).count()
    
    context = {
        'num_books': num_books,
        'num_members': num_members,
        'num_loans': num_loans,
    }
    return render(request, 'library/index.html', context=context)

# Views para o modelo Book
class BookListView(ListView):
    model = Book
    template_name = 'library/book_list.html'
    context_object_name = 'books'

class BookDetailView(DetailView):
    model = Book
    template_name = 'library/book_detail.html'

class BookCreateView(CreateView):
    model = Book
    template_name = 'library/book_form.html'
    fields = ['title', 'author', 'isbn', 'publication_date', 'total_copies']
    success_url = reverse_lazy('book_list')

    def form_valid(self, form):
        # Garante que available_copies seja igual a total_copies na criação
        form.instance.available_copies = form.instance.total_copies
        return super().form_valid(form)

class BookUpdateView(UpdateView):
    model = Book
    template_name = 'library/book_form.html'
    fields = ['title', 'author', 'isbn', 'publication_date', 'available_copies', 'total_copies']
    success_url = reverse_lazy('book_list')

    def form_valid(self, form):
        # Lógica para garantir que available_copies não exceda total_copies
        if form.instance.available_copies > form.instance.total_copies:
            form.instance.available_copies = form.instance.total_copies
        return super().form_valid(form)

class BookDeleteView(DeleteView):
    model = Book
    template_name = 'library/book_confirm_delete.html'
    success_url = reverse_lazy('book_list')

# Views para o modelo Author
class AuthorCreateView(CreateView):
    model = Author
    template_name = 'library/author_form.html'
    fields = ['name']
    success_url = reverse_lazy('author_list')

class AuthorUpdateView(UpdateView):
    model = Author
    template_name = 'library/author_form.html'
    fields = ['name']
    success_url = reverse_lazy('author_list')

class AuthorDeleteView(DeleteView):
    model = Author
    template_name = 'library/author_confirm_delete.html'
    success_url = reverse_lazy('author_list')
class AuthorListView(ListView):
    model = Author
    template_name = 'library/author_list.html'
    context_object_name = 'authors'

class AuthorDetailView(DetailView):
    model = Author
    template_name = 'library/author_detail.html'

# Views para o modelo Member
class MemberCreateView(CreateView):
    model = Member
    template_name = 'library/member_form.html'
    fields = ['name', 'email']
    success_url = reverse_lazy('member_list')

class MemberUpdateView(UpdateView):
    model = Member
    template_name = 'library/member_form.html'
    fields = ['name', 'email']
    success_url = reverse_lazy('member_list')

class MemberDeleteView(DeleteView):
    model = Member
    template_name = 'library/member_confirm_delete.html'
    success_url = reverse_lazy('member_list')
class MemberListView(ListView):
    model = Member
    template_name = 'library/member_list.html'
    context_object_name = 'members'

class MemberDetailView(DetailView):
    model = Member
    template_name = 'library/member_detail.html'

class LoanListView(ListView):
    model = Loan
    template_name = 'library/loan_list.html'
    context_object_name = 'loans'

class LoanCreateView(CreateView):
    model = Loan
    template_name = 'library/loan_form.html'
    fields = ['book', 'member', 'due_date']
    success_url = reverse_lazy('loan_list')

    def form_valid(self, form):
        with transaction.atomic():
            book = form.cleaned_data['book']
            if book.available_copies > 0:
                book.available_copies -= 1
                book.save()
                return super().form_valid(form)
            else:
                # Adicionar mensagem de erro ao formulário (opcional, mas bom para UX)
                form.add_error(None, "Não há cópias disponíveis deste livro para empréstimo.")
                return self.form_invalid(form)

def return_book(request, pk):
    loan = get_object_or_404(Loan, pk=pk)
    
    if request.method == 'POST':
        with transaction.atomic():
            # 1. Registrar a data de devolução
            loan.return_date = timezone.now().date()
            loan.save()
            
            # 2. Aumentar o número de cópias disponíveis do livro
            book = loan.book
            book.available_copies += 1
            book.save()
            
            # Redirecionar para a lista de empréstimos
            return redirect('loan_list')
            
    # Se for um GET, apenas renderiza um template de confirmação (que criaremos depois)
    return render(request, 'library/loan_confirm_return.html', {'loan': loan})