from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.http import HttpResponse
from django.urls import reverse_lazy
from .models import Product

class ProductListView(ListView):
    model = Product
    template_name = 'marketplace/home.html'
    context_object_name = 'productos'

class ProductDetailView(DetailView):
    model = Product
    template_name = 'marketplace/detalle.html'
    context_object_name = 'product'

class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    fields = ['title', 'description', 'price', 'category', 'image']
    template_name = 'marketplace/crear.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    fields = ['title', 'description', 'price', 'category', 'image']
    template_name = 'marketplace/editar.html'
    success_url = reverse_lazy('home')

class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = 'marketplace/eliminar.html'
    success_url = reverse_lazy('home')

class VistaPrivada(LoginRequiredMixin, View):
    def get(self, request):
        return HttpResponse("Vista privada: solo usuarios autenticados pueden verla.")