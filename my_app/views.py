from django.shortcuts import render,
from my_app.forms import std_form
from my_app.models import std
def details(a):
    if a.method=='POST':
        form=std_form()
        if form.is_valid():
           form.save() 
    context={
        'form':form
    }
    return render(a,'home.html',context)
# Create your views here.
