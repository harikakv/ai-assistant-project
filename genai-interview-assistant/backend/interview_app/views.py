from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import ListAPIView, RetrieveAPIView, CreateAPIView, UpdateAPIView
from django.shortcuts import get_object_or_404

from .models import InterviewQuestion, InterviewSession, InterviewAnswer
from .serializers import (
    InterviewQuestionSerializer,
    SessionSerializer,
    AnswerSerializer
)


# ✅ Fetch questions by domain and round
class InterviewQuestionsView(ListAPIView):
    serializer_class = InterviewQuestionSerializer

    def get_queryset(self):
        domain = self.kwargs.get("domain")
        round_number = self.kwargs.get("round")
        return InterviewQuestion.objects.filter(domain=domain, round=round_number)


# ✅ Create a new interview session
class CreateSessionView(CreateAPIView):
    serializer_class = SessionSerializer

    def create(self, request, *args, **kwargs):
        session = InterviewSession.objects.create(
            domain=request.data.get("domain"),
            round=request.data.get("round")
        )
        serializer = self.get_serializer(session)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


# ✅ Get details of a session + answers
class SessionDetailView(RetrieveAPIView):
    queryset = InterviewSession.objects.all()
    serializer_class = SessionSerializer
    lookup_field = "id"


# ✅ Submit an answer for a specific session
class SubmitAnswerView(CreateAPIView):
    serializer_class = AnswerSerializer

    def create(self, request, *args, **kwargs):
        session_id = self.kwargs.get("session_id")
        session = get_object_or_404(InterviewSession, id=session_id)

        answer = InterviewAnswer.objects.create(
            session=session,
            question_number=request.data.get("question_number"),
            question_text=request.data.get("question_text"),
            user_answer=request.data.get("user_answer")
        )

        serializer = self.get_serializer(answer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


# ✅ Mark session completed & save feedback
class CompleteSessionView(UpdateAPIView):
    queryset = InterviewSession.objects.all()
    serializer_class = SessionSerializer
    lookup_field = "id"

    def update(self, request, *args, **kwargs):
        session = self.get_object()
        session.completed = True
        session.feedback = request.data.get("feedback", "")
        session.save()
        serializer = self.get_serializer(session)
        return Response(serializer.data, status=status.HTTP_200_OK)
