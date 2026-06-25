from django.http import HttpResponse, HttpRequest, HttpResponseRedirect
from django.shortcuts import render, get_object_or_404

from biblioteca.forms import BibliotecaForm
from biblioteca.models import Livro


# Create your views here.
def index(request):
    livros = Livro.objects.all()
    return render(request, 'biblioteca/index.html', {'livros': livros})

def adicionar(request):
    if request.method == 'POST':
            form = BibliotecaForm(request.POST)

            if form.is_valid():
                form.save()
                return HttpResponseRedirect('/biblioteca')
            else:
                return HttpResponse(form.errors)
    return render(request, 'biblioteca/adicionar.html', {'form': BibliotecaForm})

def atualizar(request, id):
    livro = get_object_or_404(Livro, id=id)
    if request.method == 'POST':
        form = BibliotecaForm(request.POST, instance=livro)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/biblioteca')
    form = BibliotecaForm(instance=livro)
    return render(request, 'biblioteca/atualizar.html', {'form': form})

def deletar(request, id):
    livro = get_object_or_404(Livro, id=id)

    if request.method == 'POST':
        livro.delete()
        return HttpResponseRedirect('/biblioteca')

    return HttpResponse("nananinanao")