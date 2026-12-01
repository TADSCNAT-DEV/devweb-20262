from django.urls import path
from . import views
from principal.viewsclass.viewstema import AlternarTemaView

app_name = 'principal'

urlpatterns = [
    path('', views.index_publico, name='index'),
    path('adoteme/', views.index_logado, name='index_logado'),
    path('tema/alternar/', AlternarTemaView.as_view(), name='alternar_tema'),
]