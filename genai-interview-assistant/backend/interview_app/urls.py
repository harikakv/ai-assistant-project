from django.urls import path
from .views import get_questions

urlpatterns = [
    path('questions/', get_questions, name='get_questions'),
]

from django.urls import path
from . import views

urlpatterns = [
    path('start/', views.start_interview, name='start_interview'),
    path('answer/', views.answer_question, name='answer_question'),
    path('sessions/', views.list_sessions, name='list_sessions'),             # optional history
    path('sessions/<uuid:session_id>/', views.get_session, name='get_session') # session detail
]
