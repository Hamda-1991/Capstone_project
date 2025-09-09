from django.shortcuts import render
from rest_framework import viewsets, generics, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Course, Enrollment, Progress
from .serializers import CourseSerializer, EnrollmentSerializer, ProgressSerializer, UserSerializer
from django.contrib.auth.models import User
from rest_framework.decorators import api_view
# Create your views here.


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = (permissions.AllowAny,)

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = (permissions.IsAuthenticatedOrReadOnly,)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def enroll(self, request, pk=None):
        course = self.get_object()
        enrollment, created = Enrollment.objects.get_or_create(user=request.user, course=course)
        if created:
            return Response({'status':'enrolled'}, status=status.HTTP_201_CREATED)
        return Response({'status':'already enrolled'})

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def progress(self, request, pk=None):
        course = self.get_object()
        percent = request.data.get('percent')
        if percent is None:
            return Response({'error':'percent required'}, status=status.HTTP_400_BAD_REQUEST)
        progress, _ = Progress.objects.get_or_create(user=request.user, course=course)
        try:
            percent = int(percent)
        except:
            return Response({'error':'percent must be integer'}, status=status.HTTP_400_BAD_REQUEST)
        progress.percent = max(0, min(100, percent))
        progress.save()
        return Response({'percent': progress.percent})




@api_view(['GET'])
def course_list(request):
    courses = Course.objects.all()
    serializer = CourseSerializer(courses, many=True)
    return Response(serializer.data)