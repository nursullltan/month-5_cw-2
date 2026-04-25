from django.shortcuts import render
from django.views.generic import ListView, DetailView, UpdateView, DeleteView, CreateView
from django.urls import reverse_lazy
from django.db.models import Q, Avg
from django.db.models.functions import Coalesce
from django.contrib.auth.forms import UserCreationForm
from .models import Movie, Genre
from django.contrib.auth.mixins import LoginRequiredMixin


class MovieCreateView(LoginRequiredMixin, CreateView):
    model = Movie
    fields = '__all__'
    template_name = 'movie_form.html'
    success_url = reverse_lazy('movie_list')

class MovieUpdateView(LoginRequiredMixin, UpdateView):
    model = Movie
    fields = '__all__'

    
class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = 'register.html'
    success_url = reverse_lazy('login')

class MovieListView(ListView):
    model = Movie
    template_name = 'movie_list.html'
    context_object_name = 'movies'

    def get_queryset(self):
        queryset = Movie.objects.annotate(
            avg_rating=Coalesce(Avg('ratings__value'), 0.0)
        ).select_related('genre')

        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(title__icontains=q)

        genre_id = self.request.GET.get('genre')
        if genre_id:
            queryset = queryset.filter(genre_id=genre_id)

        return queryset.order_by('-avg_rating')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['genres'] = Genre.objects.all() # Для вывода списка жанров в шаблоне
        return context

class MovieDetailView(DetailView):
    model = Movie
    template_name = 'movie_detail.html'

class MovieCreateView(CreateView):
    model = Movie
    fields = '__all__'
    template_name = 'movie_form.html'
    success_url = reverse_lazy('movie_list')

class MovieUpdateView(UpdateView):
    model = Movie
    fields = '__all__'
    template_name = 'movie_form.html'
    success_url = reverse_lazy('movie_list')

class MovieDeleteView(DeleteView):
    model = Movie
    template_name = 'movie_confirm_delete.html'
    success_url = reverse_lazy('movie_list')