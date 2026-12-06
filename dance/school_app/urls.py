from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('classes/', views.classes, name='classes'),
    path('gallery/', views.gallery, name='gallery'),
    path('contact/', views.contact, name='contact'),
    path('course_dawyebiti/', views.course_dawyebiti, name='course_dawyebiti'),
    path('course_sakoncerto/', views.course_sakoncerto, name='course_sakoncerto'),
    path('course_samoyvarulo/', views.course_samoyvarulo, name='course_samoyvarulo'),
    path('gallery_koncertebi/', views.gallery_koncertebi, name='gallery_koncertebi'),
    path('gallery_gamzadeba/', views.gallery_gamzadeba, name='gallery_gamzadeba'),
    path('gallery_repeticia/', views.gallery_repeticia, name='gallery_repeticia'),
    path('gallery_zborebi/', views.gallery_zborebi, name='gallery_zborebi'),
    path('gallery_jildoebi/', views.gallery_jildoebi, name='gallery_jildoebi'),
]