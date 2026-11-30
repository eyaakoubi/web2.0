from django.shortcuts import render
from django.http import HttpResponse, Http404
from .models import Doctor
from django.views.generic import (ListView,CreateView) 
from django.urls import reverse_lazy

def home(req,name):
    return HttpResponse(f"hello{name}")
def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request,'liste.html',{
        'doctors':liste
    })
class ListDoctorView(ListView):
    model=Doctor
    templete_name='liste.html'
    context_object_name='doctors'

class AddDoctorView(CreateView):
    model=Doctor
    templete_name='form.html'
    fields='__all__'
    success_url = reverse_lazy('listedoctors')
def detailDoctor(req,id):
    try:
        doctor=Doctor.objects.get(pk=id)
        liste_app=doctor.appointements.all()
    except Doctor.DoesNotExist:
        raise Http404("Le docteur n'existe pas")
    return render(req,'detail_doctor.html',{
        'doc':doctor, 'liste' : liste_app
    })
