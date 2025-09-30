from django.shortcuts import render

# Create your views here.
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.http import HttpResponse
from django.contrib.auth.mixins import LoginRequiredMixin

class VistaPrivada(LoginRequiredMixin, View):
    def get(self, request):
        return HttpResponse("Vista privada: solo usuarios autenticados pueden verla.")
class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = 'usuarios/signup.html'
    success_url = reverse_lazy('login')


class VistaPrivada(LoginRequiredMixin, View):
    def get(self, request):
        return HttpResponse("Vista privada: solo usuarios autenticados pueden verla.")
