from django.urls import path
from . import views


urlpatterns = [

    path('', views.index, name="index"),

    path('disciplinas/', views.disciplinas, name="disciplinas"),

    path('acesso/', views.acesso, name="acesso"),

    path('livro/', views.livro, name="livro"),

    path('disciplinas-vazia/', views.disciplinas_vazia, name="disciplinas_vazia"),

    path('prioridade/', views.prioridade, name="prioridade"),

    path('alunos/', views.alunos, name="alunos"),

    path('alerta/', views.alerta, name="alerta"),

]