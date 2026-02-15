from django.shortcuts import render
from django.shortcuts import redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login as login_django
from django.contrib.auth.decorators import login_required

# Create your views here.
def cadastro(request):
    if request.method == "GET":
       return render(request, 'registration\cadastro.html')
    else: 
        username = request.POST.get('username')
        senha = request.POST.get('senha')

        user = User.objects.filter(username=username).first()

        if user:
            return HttpResponse('Usuário já cadastrado')
        
        user = User.objects.create_user(username=username, password=senha)
        user.save()

        return HttpResponse("Usuário cadastrado")
                  

def login (request):
    if request.method == "GET":
       return render(request, 'registration\login.html')

    username = request.POST.get('username')
    senha = request.POST.get('senha')

    user = authenticate(username=username, password=senha)

    if user:
        login_django(request, user)
        return HttpResponse ('autenticado')
    else:
        return HttpResponse('Email ou senha inválidos')


def home_redirect(request):
    return redirect('/auth/login/')

@login_required(login_url="/auth/login/")
def plataforma(request):
         return HttpResponse('Plataforma')


