from django.urls import path
from .views import register, questions, submit_exam
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('register/', register),
    path('login/', TokenObtainPairView.as_view()),
    path('questions/', questions),
    path('submit/', submit_exam),
]
