from django.shortcuts import render, redirect, get_object_or_404
from .models import Livro, Autor
from django.contrib import messages



def lista_autores(request):
    autores = Autor.objects.all().order_by('nome')
    return render(request, 'livros/autor_lista.html', {'autores': autores})

def criar_autor(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        nacionalidade = request.POST.get('nacionalidade')
        data_nascimento = request.POST.get('data_nascimento')
        
        Autor.objects.create(
            nome=nome,
            nacionalidade=nacionalidade,
            data_nascimento=data_nascimento
        )
        messages.success(request, 'Autor criado com sucesso!')
        return redirect('lista_autores')
    
    return render(request, 'livros/autor_form.html')

def editar_autor(request, id):
    autor = get_object_or_404(Autor, id=id)
    
    if request.method == 'POST':
        autor.nome = request.POST.get('nome')
        autor.nacionalidade = request.POST.get('nacionalidade')
        autor.data_nascimento = request.POST.get('data_nascimento')
        autor.save()
        messages.success(request, 'Autor atualizado com sucesso!')
        return redirect('lista_autores')
    
    return render(request, 'livros/autor_form.html', {'autor': autor})

def deletar_autor(request, id):
    autor = get_object_or_404(Autor, id=id)
    
    if request.method == 'POST':
        autor.delete()
        messages.success(request, 'Autor deletado com sucesso!')
        return redirect('lista_autores')
    
    return render(request, 'livros/autor_confirmar_delete.html', {'autor': autor})




def lista_livros(request):
    livros = Livro.objects.all().select_related('autor').order_by('titulo')
    return render(request, 'livros/livro_lista.html', {'livros': livros})

def criar_livro(request):
    autores = Autor.objects.all().order_by('nome')
    
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        autor_id = request.POST.get('autor')
        isbn = request.POST.get('isbn')
        categoria = request.POST.get('categoria')
        ano_publicacao = request.POST.get('ano_publicacao')
        paginas = request.POST.get('paginas')
        disponivel = request.POST.get('disponivel') == 'on'
        
        Livro.objects.create(
            titulo=titulo,
            autor_id=autor_id,
            isbn=isbn,
            categoria=categoria,
            ano_publicacao=ano_publicacao,
            paginas=paginas,
            disponivel=disponivel
        )
        messages.success(request, 'Livro criado com sucesso!')
        return redirect('lista_livros')
    
    return render(request, 'livros/livro_form.html', {'autores': autores})

def editar_livro(request, id):
    livro = get_object_or_404(Livro, id=id)
    autores = Autor.objects.all().order_by('nome')
    
    if request.method == 'POST':
        livro.titulo = request.POST.get('titulo')
        livro.autor_id = request.POST.get('autor')
        livro.isbn = request.POST.get('isbn')
        livro.categoria = request.POST.get('categoria')
        livro.ano_publicacao = request.POST.get('ano_publicacao')
        livro.paginas = request.POST.get('paginas')
        livro.disponivel = request.POST.get('disponivel') == 'on'
        livro.save()
        messages.success(request, 'Livro atualizado com sucesso!')
        return redirect('lista_livros')
    
    return render(request, 'livros/livro_form.html', {'livro': livro, 'autores': autores})

def deletar_livro(request, id):
    livro = get_object_or_404(Livro, id=id)
    
    if request.method == 'POST':
        livro.delete()
        messages.success(request, 'Livro deletado com sucesso!')
        return redirect('lista_livros')
    
    return render(request, 'livros/livro_confirmar_delete.html', {'livro': livro})

def home(request):
    total_livros = Livro.objects.count()
    total_autores = Autor.objects.count()
    livros_disponiveis = Livro.objects.filter(disponivel=True).count()
    
    context = {
        'total_livros': total_livros,
        'total_autores': total_autores,
        'livros_disponiveis': livros_disponiveis,
    }
    return render(request, 'livros/home.html', context)