from django import forms
from .models import Funcionario
from .models import Justificativa
from .models import Aviso
from .models import FuncionarioDoMes

#funcionario
class FuncionarioForm(forms.ModelForm):
    class Meta:
        model = Funcionario
        fields = ['nome', 'matricula', 'departamento', 'cargo']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome do funcionário'}),
            'matricula': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Matrícula do funcionário'}),
            'departamento': forms.Select(attrs={'class': 'form-select'}),
            'cargo': forms.Select(attrs={'class': 'form-select'}),

        } 
#registrar ponto
class RegistroForm(forms.Form):
    funcionario = forms.ModelChoiceField(
        queryset=Funcionario.objects.all(),
        label="Funcionário",
        empty_label="-- Selecione --",
        widget=forms.Select(attrs={'class': 'form-select'})
    )

#justificativas
class JustificativaForm(forms.ModelForm):
    class Meta:
        model = Justificativa
        fields = ['funcionario', 'motivo', 'aprovado']
        widgets = {
            'funcionario': forms.Select(attrs={'class': 'form-select'}),
            'motivo': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Digite o motivo da justificativa'
            }),
            'aprovado': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        
#avisos
class AvisoForm(forms.ModelForm):
    class Meta:
        model = Aviso
        fields = ['titulo', 'descricao', 'data']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título do aviso'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Digite o aviso'}),
            'data': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

#funcionario do mes
class MesForm(forms.ModelForm):
    class Meta:
        model = FuncionarioDoMes
        fields = ['funcionario', 'mes', 'ano', 'destaque']
        widgets = {
            'funcionario': forms.Select(attrs={'class': 'form-control'}),
            'mes': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Mês'}),
            'ano': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ano'}),
            'destaque': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Motivo do destaque'}),
        }