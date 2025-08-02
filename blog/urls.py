from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [    
    path('',views.home,name='home'),
    path('add/',views.add,name='add'),
    path('edit/<int:pk>/',views.edit,name='edit'),
    path('delete/<int:pk>/',views.delete,name='delete'),
    path('ragister/',views.ragister,name='ragister'),
    path('login/',views.login,name='login'),
    path('logout/',views.logout,name='logout'),
]