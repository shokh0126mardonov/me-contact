from django.shortcuts import render
from django.shortcuts import render,redirect
from django.http import HttpRequest,HttpResponse

def home_page(request:HttpRequest)->HttpResponse:
    if request.method == 'GET':
        return render(
            request=request,template_name='home.html'
        )