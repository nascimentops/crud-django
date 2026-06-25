from django.forms import ModelForm

from .models import Livro


class BibliotecaForm(ModelForm):
    class Meta:
        model = Livro
        fields = ['titulo', 'descricao', 'autor', 'ano']