from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    
    
    path('autores/', views.lista_autores, name='lista_autores'),
    path('autores/criar/', views.criar_autor, name='criar_autor'),
    path('autores/editar/<int:id>/', views.editar_autor, name='editar_autor'),
    path('autores/deletar/<int:id>/', views.deletar_autor, name='deletar_autor'),
    
    
    path('livros/', views.lista_livros, name='lista_livros'),
    path('livros/criar/', views.criar_livro, name='criar_livro'),
    path('livros/editar/<int:id>/', views.editar_livro, name='editar_livro'),
    path('livros/deletar/<int:id>/', views.deletar_livro, name='deletar_livro'),
]