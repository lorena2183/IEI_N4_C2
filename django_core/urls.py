"""
URL configuration for django_core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from rest_framework import permissions
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from diario_personal import views
from diario_personal.forms import UsuarioAuthenticationForm


schema_view = get_schema_view(
    openapi.Info(
        title="API Diario Personal",
        default_version='v1',
        description="Documentación de la API del Diario Personal",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/login/', auth_views.LoginView.as_view(
        form_class=UsuarioAuthenticationForm,
        template_name='registration/login.html',
    ), name='accounts_login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='accounts_logout'),
    path('accounts/password_reset/', auth_views.PasswordResetView.as_view(
        template_name='registration/password_reset_form.html',
    ), name='password_reset'),
    path('accounts/password_reset/done/', auth_views.PasswordResetDoneView.as_view(
        template_name='registration/password_reset_done.html',
    ), name='password_reset_done'),
    path('accounts/reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='registration/password_reset_confirm.html',
    ), name='password_reset_confirm'),
    path('accounts/reset/done/', auth_views.PasswordResetCompleteView.as_view(
        template_name='registration/password_reset_complete.html',
    ), name='password_reset_complete'),
    path('login/', views.inicio, name='login'),
    path('logout/', views.salir, name='logout'),
    path('registro/', views.registro, name='registro'),
    path('', views.inicio, name='inicio'),
    path(
    'swagger/',
    schema_view.with_ui('swagger', cache_timeout=0),
    name='schema-swagger-ui',
),

path(
    'redoc/',
    schema_view.with_ui('redoc', cache_timeout=0),
    name='schema-redoc',
),
    path('diario_personal/',include('diario_personal.urls'))
]

handler403 = 'diario_personal.views.error_403'
handler404 = 'diario_personal.views.error_404'

