from django.urls import path
from . import views

urlpatterns = [
    path('', views.presidents_list, name='presidents'),
    path('vote/<int:president_id>/<int:value>/', views.vote_president, name='vote_president'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
