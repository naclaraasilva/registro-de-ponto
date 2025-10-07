from django.shortcuts import render, redirect, get_object_or_404
from .models import Funcionario, Justificativa, RegistroPonto, Aviso
from .forms import FuncionarioForm, JustificativaForm, AvisoForm, FuncionarioDoMes, MesForm, RegistroForm
from django.utils import timezone

#home
def index(request):
    return render(request, 'registro/home.html')


#cad funcionario
def cadastrar_funcionario(request):
    if request.method == 'POST':
        form = FuncionarioForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = FuncionarioForm()
    return render(request, 'registro/funcionario.html', {'form': form})

def listar_funcionarios(request):
    funcionarios = Funcionario.objects.all()
    return render(request, 'registro/listar_funcionarios.html', {'funcionarios': funcionarios})

def editar_funcionario(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)
    if request.method == "POST":
        form = FuncionarioForm(request.POST, instance=funcionario)
        if form.is_valid():
            form.save()
            return redirect('listar_funcionarios')
    else:
        form = FuncionarioForm(instance=funcionario)
    return render(request, 'registro/funcionario.html', {'form': form})

def excluir_funcionario(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)
    if request.method == "POST":
        funcionario.delete()
    return redirect('listar_funcionarios')


#cad justificativas
def lista_justificativas(request):
    justificativas = Justificativa.objects.all()
    return render(request, 'registro/justificativas.html', {'justificativas': justificativas})

def justificar_ponto(request):
    if request.method == 'POST':
        form = JustificativaForm(request.POST)
        if form.is_valid():
            justificativa = form.save(commit=False)
            justificativa.data = timezone.now().date()
            justificativa.aprovado = True
            justificativa.save()
    else:
        form = JustificativaForm()
    return render(request, 'registro/justificar_ponto.html', {'form': form})

def editar_justificativa(request, id):
    justificativa = get_object_or_404(Justificativa, id=id)
    if request.method == 'POST':
        form = JustificativaForm(request.POST, instance=justificativa)
        if form.is_valid():
            form.save()
            return redirect('lista_justificativas')
    else:
        form = JustificativaForm(instance=justificativa)
    return render(request, 'registro/justificar_ponto.html', {'form': form})

def excluir_justificativa(request, id):
    justificativa = get_object_or_404(Justificativa, id=id)
    justificativa.delete()
    return redirect('lista_justificativas')


#registrar ponto
def registrar_ponto(request):
    mensagem = None
    form = RegistroForm()
    
    if request.method == "POST":
        funcionario_id = request.POST.get("funcionario")
        acao = request.POST.get("acao")

        if not funcionario_id:
            mensagem = "Selecione um funcionário!"
        else:
            funcionario = get_object_or_404(Funcionario, id=funcionario_id)

            if acao in ["entrada", "saida"]:
                registro, created = RegistroPonto.objects.get_or_create(
                    funcionario=funcionario,
                    data=timezone.localdate()
                )

                if acao == "entrada":
                    registro.hora_entrada = timezone.localtime().time()
                    mensagem = f"Entrada registrada para {funcionario.nome}"
                elif acao == "saida":
                    registro.hora_saida = timezone.localtime().time()
                    mensagem = f"Saída registrada para {funcionario.nome}"
                    
                registro.save()

            elif acao == "ver_horarios":
                return redirect(f"/mostrar_ponto/?funcionario_id={funcionario.id}")

    else:
        form = RegistroForm()

    return render(request, "registro/registrar_ponto.html", {"form": form, "mensagem": mensagem})

def mostrar_ponto(request):
    funcionario_id = request.GET.get("funcionario_id")
    funcionario = get_object_or_404(Funcionario, id=funcionario_id)
    registros = RegistroPonto.objects.filter(funcionario=funcionario).order_by('-data')
    return render(request, 'registro/mostrar_ponto.html', {'funcionario': funcionario, 'registros': registros})

def editar_ponto(request, id):
    registro = get_object_or_404(RegistroPonto, id=id)
    if request.method == 'POST':
        hora_entrada = request.POST.get('hora_entrada')
        hora_saida = request.POST.get('hora_saida')

        if hora_entrada:
            registro.hora_entrada = hora_entrada
        if hora_saida:
            registro.hora_saida = hora_saida

        registro.save()
        return redirect(f"/mostrar_ponto/?funcionario_id={registro.funcionario.id}")

    return render(request, 'registro/editar_ponto.html', {'registro': registro})

def excluir_ponto(request, id):
    registro = get_object_or_404(RegistroPonto, id=id)
    funcionario_id = registro.funcionario.id
    registro.delete()
    return redirect(f"/mostrar_ponto/?funcionario_id={funcionario_id}")

#cad aviso
def cadastrar_aviso(request):
    if request.method == 'POST':
        form = AvisoForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = AvisoForm()
    return render(request, 'registro/cadastrar_aviso.html', {'form': form})

def listar_avisos(request):
    avisos = Aviso.objects.all().order_by('-data')
    return render(request, 'registro/listar_avisos.html', {'avisos': avisos})

def editar_aviso(request, aviso_id):
    aviso = get_object_or_404(Aviso, id=aviso_id)
    if request.method == 'POST':
        form = AvisoForm(request.POST, instance=aviso)
        if form.is_valid():
            form.save()
            return redirect('listar_avisos')
    else:
        form = AvisoForm(instance=aviso)
    return render(request, 'registro/cadastrar_aviso.html', {'form': form})

def excluir_aviso(request, aviso_id):
    aviso = get_object_or_404(Aviso, id=aviso_id)
    aviso.delete()
    return redirect('listar_avisos')


#cad funcionarioMes
def listar_mes(request):
    funcionarios_mes = FuncionarioDoMes.objects.all().order_by('-ano', '-mes')
    return render(request, 'registro/listar_mes.html', {'funcionarios_mes': funcionarios_mes})

def cadastrar_mes(request):
    if request.method == 'POST':
        form = MesForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = MesForm()
    return render(request, 'registro/cadastrar_mes.html', {'form': form})

def editar_mes(request, id):
    funcionario_mes = get_object_or_404(FuncionarioDoMes, id=id)
    if request.method == 'POST':
        form = MesForm(request.POST, instance=funcionario_mes)
        if form.is_valid():
            form.save()
            return redirect('listar_mes')
    else:
        form = MesForm(instance=funcionario_mes)
    return render(request, 'registro/cadastrar_mes.html', {'form': form})

def excluir_mes(request, id):
    funcionario_mes = get_object_or_404(FuncionarioDoMes, id=id)
    funcionario_mes.delete()
    return redirect('listar_mes')

def editar_mes(request, id):
    destaque = get_object_or_404(FuncionarioDoMes, id=id)
    if request.method == 'POST':
        form = MesForm(request.POST, instance=destaque)
        if form.is_valid():
            form.save()
            return redirect('listar_funcionarios_mes')
    else:
        form = MesForm(instance=destaque)
    return render(request, 'registro/cadastrar_funcionario_mes.html', {'form': form})

def excluir_mes(request, id):
    destaque = get_object_or_404(FuncionarioDoMes, id=id)
    destaque.delete()
    return redirect('listar_funcionarios_mes')

#sobre
def registro_sobre(request):
    return render(request, 'registro/sobre.html')
