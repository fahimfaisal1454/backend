from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClassRoutineViewSet, ExamRoutineViewSet, SyllabusViewSet, ResultViewSet

router = DefaultRouter()
router.register(r'class-routines', ClassRoutineViewSet)
router.register(r'exam-routines', ExamRoutineViewSet)
router.register(r'syllabus', SyllabusViewSet)
router.register(r'results', ResultViewSet)

urlpatterns = [
    path('', include(router.urls)),
] 