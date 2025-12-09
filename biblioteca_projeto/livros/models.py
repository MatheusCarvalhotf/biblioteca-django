from django.db import models

class Autor(models.Model):
    nome = models.CharField(max_length=200, verbose_name="Nome do Autor")
    nacionalidade = models.CharField(max_length=100, verbose_name="Nacionalidade")
    data_nascimento = models.DateField(verbose_name="Data de Nascimento")
    
    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autores"
    
    def __str__(self):
        return self.nome


class Livro(models.Model):
    CATEGORIAS = [
        ('FIC', 'Ficção'),
        ('NAO', 'Não-Ficção'),
        ('BIO', 'Biografia'),
        ('TEC', 'Técnico'),
        ('ROM', 'Romance'),
    ]
    
    titulo = models.CharField(max_length=200, verbose_name="Título")
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, verbose_name="Autor")
    isbn = models.CharField(max_length=13, unique=True, verbose_name="ISBN")
    categoria = models.CharField(max_length=3, choices=CATEGORIAS, verbose_name="Categoria")
    ano_publicacao = models.IntegerField(verbose_name="Ano de Publicação")
    paginas = models.IntegerField(verbose_name="Número de Páginas")
    disponivel = models.BooleanField(default=True, verbose_name="Disponível")
    
    class Meta:
        verbose_name = "Livro"
        verbose_name_plural = "Livros"
    
    def __str__(self):
        return f"{self.titulo} - {self.autor.nome}"