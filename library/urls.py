from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    
    # Rotas para Livros
    path('livros/', views.BookListView.as_view(), name='book_list'),
    path('livros/<int:pk>/', views.BookDetailView.as_view(), name='book_detail'),
    path('livros/novo/', views.BookCreateView.as_view(), name='book_create'),
    path('livros/<int:pk>/editar/', views.BookUpdateView.as_view(), name='book_update'),
    path('livros/<int:pk>/deletar/', views.BookDeleteView.as_view(), name='book_delete'),
    
    # Rotas para Autores
    path('autores/', views.AuthorListView.as_view(), name='author_list'),
    path('autores/<int:pk>/', views.AuthorDetailView.as_view(), name='author_detail'),
    path('autores/novo/', views.AuthorCreateView.as_view(), name='author_create'),
    path('autores/<int:pk>/editar/', views.AuthorUpdateView.as_view(), name='author_update'),
    path('autores/<int:pk>/deletar/', views.AuthorDeleteView.as_view(), name='author_delete'),
    
    # Rotas para Membros
    path('membros/', views.MemberListView.as_view(), name='member_list'),
    path('membros/<int:pk>/', views.MemberDetailView.as_view(), name='member_detail'),
    path('membros/novo/', views.MemberCreateView.as_view(), name='member_create'),
    path('membros/<int:pk>/editar/', views.MemberUpdateView.as_view(), name='member_update'),
    path('membros/<int:pk>/deletar/', views.MemberDeleteView.as_view(), name='member_delete'),
    
    # Rotas para Empréstimos
    path('emprestimos/', views.LoanListView.as_view(), name='loan_list'),
    path('emprestimos/novo/', views.LoanCreateView.as_view(), name='loan_create'),
    path('emprestimos/<int:pk>/devolver/', views.return_book, name='return_book'),
]
