from django.contrib import admin
from .models import Author, Book, Member, Loan

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'available_copies', 'total_copies')
    list_filter = ('author',)
    search_fields = ('title', 'isbn')

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'registration_date')
    search_fields = ('name', 'email')

@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('book', 'member', 'loan_date', 'due_date', 'return_date')
    list_filter = ('loan_date', 'due_date', 'return_date')
    search_fields = ('book__title', 'member__name')
