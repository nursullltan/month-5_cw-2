from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import *

urlpatterns = [
    path('', MovieListView.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailView.as_view(), name='movie_detail'),

    path('add/', MovieCreateView.as_view(), name='movie_add'),
    path('edit/<int:pk>/', MovieUpdateView.as_view(), name='movie_edit'),
    path('delete/<int:pk>/', MovieDeleteView.as_view(), name='movie_delete'),

    path('register/', RegisterView.as_view(), name='register'),

    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]