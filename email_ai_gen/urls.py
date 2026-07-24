from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('email/',views.email_form, name='email'),
    path('result/',views.result, name='result')
]