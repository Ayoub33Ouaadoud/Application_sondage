from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views
from django.contrib.auth import views as auth_views


app_name = 'sondages'
urlpatterns = [
    path('', views.index, name='index'),
    path('<int:question_id>/', views.detail, name='detail'),
    path('<int:question_id>/vote/', views.vote, name='vote'),
    path('<int:question_id>/resultats/', views.resultats, name='resultats'),
    path('ajouter/', views.ajouter_sondage, name='ajouter'),
    path('connexion/', views.connexion, name='connexion'),
    path('<int:question_id>/supprimer/', views.supprimer_sondage, name='supprimer'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]

