from django.urls import path
from .views import ParagraphView

urlpatterns = [
    path('add/', ParagraphView.as_view()),
]