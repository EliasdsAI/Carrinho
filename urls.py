from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include

from . import views
from .views import addcarrinho, mostracarrinho, finalizar_compra

urlpatterns = [

    path('mostracarrinho/', mostracarrinho, name='mostracarrinho'),
    path('addcarrinho/<int:produto_id>/', addcarrinho, name='addcarrinho'),
    path('finalizar_compra/', finalizar_compra, name='finalizar_compra'),
    path('carrinho/atualizar/<int:produto_id>/<str:acao>/', views.atualizar_carrinho,name='atualizar_carrinho'),

              ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

