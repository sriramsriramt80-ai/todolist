from django.urls import path
from base import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),

    path('list/', views.tasklist, name='list'),
    path('create/', views.taskcreate, name='create'),
    path('update/<int:id>/', views.taskupdate, name='update'),
    path('delete/<int:id>/', views.taskdelete, name='delete'),
    



    
    
]