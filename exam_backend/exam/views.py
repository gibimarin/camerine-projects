from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User

from .models import Question, Result
from .serializers import RegisterSerializer, QuestionSerializer



@api_view(['POST'])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "Registration successful"},
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def questions(request):
    qs = Question.objects.all()
    serializer = QuestionSerializer(qs, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def submit_exam(request):
    answers = request.data.get('answers', {})
    questions = Question.objects.all()
    score = 0

    for q in questions:
        if str(q.id) in answers:
            if q.correct_answer == answers[str(q.id)]:
                score += 1

    Result.objects.create(
        student=request.user,
        score=score,
        total=questions.count()
    )

    return Response({
        "score": score,
        "total": questions.count()
    })
