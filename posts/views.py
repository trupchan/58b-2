from django.http import HttpResponse
from django.shortcuts import render


# Create your views here.
def text_response(request):
    return HttpResponse("Привет! Это текстовый ответ Джанго")

def html_response(request):
    return render(request, 'posts/example.html', {'name': 'Ислам'})
