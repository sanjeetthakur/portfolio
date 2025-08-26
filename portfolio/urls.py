from . import views
from django.urls import path

urlpatterns = [
    path('', views.portfolio, name='portfolio'),
    path('contact/', views.contact_submit, name='contact_submit'),
    path('resume/', views.resume_download, name='resume_download'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('project/<int:pk>/', views.project_detail, name='project_detail'),
]
