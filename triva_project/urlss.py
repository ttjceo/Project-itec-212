from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('signup/', views.signup, name='signup'),

    path('login/',
         views.TrivaLoginView.as_view(),
         name='login'),

    path('logout/',
         auth_views.LogoutView.as_view(), name='logout'),

    path('triva/', views.triva_page, name='triva'),

    path('chat/', views.chat, name='chat'),
]
