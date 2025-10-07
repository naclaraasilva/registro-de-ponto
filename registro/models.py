from django.db import models

#funcionario
class Funcionario(models.Model):
    nome = models.CharField(max_length=100)
    matricula = models.CharField(max_length=20, unique=True)  # substituído o email
    departamento = models.ForeignKey("Departamento", on_delete=models.SET_NULL, null=True, blank=True)
    cargo = models.ForeignKey("Cargo", on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.nome} ({self.matricula})"

#registrar ponto
class RegistroPonto(models.Model):
    funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)
    data = models.DateField(auto_now_add=True)
    hora_entrada = models.TimeField(null=True, blank=True)
    hora_saida = models.TimeField(null=True, blank=True)
    localizacao = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.funcionario.nome} - {self.data}"

#departamento foreignkey 
class Departamento(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome

#cargo foreignkey
class Cargo(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)

    def __str__(self):
        return self.nome

#justificatuvas
class Justificativa(models.Model):
    funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)
    data = models.DateField()
    motivo = models.TextField()
    aprovado = models.BooleanField()

    def __str__(self):
        return f"Justificativa de {self.funcionario.nome} em {self.data}"

#avisos
class Aviso(models.Model):
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    data = models.DateField() 

    def __str__(self):
        return f"{self.titulo} - {self.data}"

#funcionario do mes
class FuncionarioDoMes(models.Model):
    funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)
    mes = models.CharField(max_length=20) 
    ano = models.PositiveIntegerField()
    destaque = models.TextField(blank=True, null=True) 

    def __str__(self):
        return f"{self.funcionario.nome} - {self.mes}/{self.ano}"