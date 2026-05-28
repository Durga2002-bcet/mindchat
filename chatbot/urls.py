from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/new-session/', views.new_session, name='new_session'),
    path('api/sessions/', views.get_all_sessions, name='all_sessions'),
    path('api/session/<str:session_id>/messages/', views.get_session_messages, name='session_messages'),
    path('api/chat/', views.send_message, name='send_message'),
    path('api/session/<str:session_id>/delete/', views.delete_session, name='delete_session'),
]
