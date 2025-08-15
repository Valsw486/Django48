
from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def index(request):
    return HttpResponse("<h1>Это мой первый проект на Django</h1>")

def new(request):
  return HttpResponse("<h2>Это вторая страница моего проекта на Django</h2>")


def data(request):
  return HttpResponse("<h3>Это третья страница моего проекта на Django</h3>")


def test(request):
  return HttpResponse("<h4>Это четвертая страница моего проекта на Django</h4>")

