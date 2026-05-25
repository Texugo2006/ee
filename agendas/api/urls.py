# agenda/urls.py

from django.urls import path
from .views import (
    PessoaListCreateView,
    PessoaDetailView,
    AgendaListCreateView,
    AgendaDetailView,
)

urlpatterns = [
    # Pessoas
    path("pessoas/", PessoaListCreateView.as_view(), name="pessoa-list-create"),
    path("pessoas/<int:pk>/", PessoaDetailView.as_view(), name="pessoa-detail"),

    # Agendas
    path("agendas/", AgendaListCreateView.as_view(), name="agenda-list-create"),
    path("agendas/<int:pk>/", AgendaDetailView.as_view(), name="agenda-detail"),
]