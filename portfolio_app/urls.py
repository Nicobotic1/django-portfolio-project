from django.urls import path
from . import views

# Urls for each of the pages.
urlpatterns = [
    path('home/', views.index, name = 'index'),
    path('students/', views.StudentListView.as_view(), name = 'student-list'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'),
    path('students/<int:pk>/portfolio/', views.PortfolioDetailView.as_view(), name='portfolio-detail'),
    path('students/create/', views.StudentCreateView.as_view(), name='student-create'),
    path('students/<int:pk>/update/', views.StudentUpdateView.as_view(), name='student-update'),
    path('students/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='student-delete'),
    path('students/<int:pk>/portfolio/create', views.PortfolioCreateView.as_view(), name='portfolio-create')
]