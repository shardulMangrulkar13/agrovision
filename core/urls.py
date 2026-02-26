from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('predict/', views.predict, name='predict'),
    path('result/<int:pk>/', views.result, name='result'),
    path('history/', views.history, name='history'),
    path('chatbot/', views.chatbot, name='chatbot'),
    path('api/chatbot-response/', views.chatbot_response, name='chatbot_response'),
]
