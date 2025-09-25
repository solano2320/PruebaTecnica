from django.urls import path
from .views import SignUp,Login,Verusuario


urlpatterns = [
    path('SignUp',SignUp.as_view(),name='SignUp'),
    path('Login',Login.as_view(),name='Login'),
    path('Verusuario',Verusuario.as_view(),name='Verusuario'),
]