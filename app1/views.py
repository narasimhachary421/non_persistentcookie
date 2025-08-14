from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def view1(request):
    name=request.GET.get('name')
    link="<a href='/find'>find my name</a>"
    respones=HttpResponse(link)
    respones.set_cookie('name',name)
    return respones
def view2(request):
    name=request.COOKIES.get('name')
    res=HttpResponse("your name is "+name)
    return res
def home(request):
    respones=render(request,"home.html",context={})
    return respones
