from django.shortcuts import render


# Questão 1
def index(request):

    nome_usuario = "Estudante IFRN"

    contexto = {
        "nome_usuario": nome_usuario
    }

    return render(request, "index.html", contexto)



# Questão 2
def disciplinas(request):

    disciplinas = [
        "Django",
        "Python",
        "HTML"
    ]

    contexto = {
        "disciplinas": disciplinas
    }

    return render(request, "disciplinas.html", contexto)



# Questão 3
def acesso(request):

    autorizado = True

    contexto = {
        "autorizado": autorizado
    }

    return render(request, "acesso.html", contexto)



# Questão 4
def livro(request):

    livro = {
        "titulo": "Dom Casmurro",
        "autor": "Machado de Assis",
        "ano": 1899
    }

    contexto = {
        "livro": livro
    }

    return render(request,"livro.html",contexto)



# Questão 5
def disciplinas_vazia(request):

    disciplinas = []

    contexto = {
        "disciplinas": disciplinas
    }

    return render(request,"disciplinas_vazia.html",contexto)



# Questão 6
def prioridade(request):

    nivel_prioridade = 2

    contexto = {
        "nivel_prioridade": nivel_prioridade
    }

    return render(request,"prioridade.html",contexto)



# Questão 7 e 8
def alunos(request):

    alunos = [

        {
            "nome":"João",
            "matricula":"001"
        },

        {
            "nome":"Maria",
            "matricula":"002"
        },

        {
            "nome":"Ana",
            "matricula":"003"
        }

    ]

    contexto = {
        "alunos":alunos
    }


    return render(request,"alunos.html",contexto)



# Questão 10
def alerta(request):

    mostrar_alerta = True


    contexto = {

        "mostrar_alerta": mostrar_alerta

    }


    return render(request,"alerta.html",contexto)