from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="index"),
    path('contact', views.contact, name='contact'),
    path('<int:id>', views.spa, name='spa'),
    path('about', views.haqida, name='about'),
    path('category/<int:category_id>/', views.category_news, name='category_news'),
]
