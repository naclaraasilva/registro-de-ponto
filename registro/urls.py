from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.index, name='index'),

    path('cadastrar-funcionario/', views.cadastrar_funcionario, name='cadastrar_funcionario'),
    path('listar-funcionarios/', views.listar_funcionarios, name='listar_funcionarios'),
    path('editar-funcionario/<int:id>/', views.editar_funcionario, name='editar_funcionario'),
    path('excluir-funcionario/<int:id>/', views.excluir_funcionario, name='excluir_funcionario'),

    path('justificativas/', views.lista_justificativas, name='lista_justificativas'),
    path('justificar/', views.justificar_ponto, name='justificar_ponto'),
    path('editar-justificativa/<int:id>/', views.editar_justificativa, name='editar_justificativa'),
    path('excluir-justificativa/<int:id>/', views.excluir_justificativa, name='excluir_justificativa'),

    path('registrar_ponto/', views.registrar_ponto, name='registrar_ponto'),
    path('mostrar_ponto/', views.mostrar_ponto, name='mostrar_ponto'),
    path('editar-ponto/<int:id>/', views.editar_ponto, name='editar_ponto'),
    path('excluir-ponto/<int:id>/', views.excluir_ponto, name='excluir_ponto'),
    
    path('cadastrar_aviso/', views.cadastrar_aviso, name='cadastrar_aviso'),
    path('listar_avisos/', views.listar_avisos, name='listar_avisos'),
    path('editar_aviso/<int:aviso_id>/', views.editar_aviso, name='editar_aviso'),
    path('excluir_aviso/<int:aviso_id>/', views.excluir_aviso, name='excluir_aviso'),
    
    path('listar-mes/', views.listar_mes, name='listar_mes'),
    path('cadastrar-mes/', views.cadastrar_mes, name='cadastrar_mes'),
    path('editar-mes/<int:id>/', views.editar_mes, name='editar_mes'),
    path('excluir-mes/<int:id>/', views.excluir_mes, name='excluir_mes'),

    path('registro_sobre/', views.registro_sobre, name='registro_sobre'),
]
