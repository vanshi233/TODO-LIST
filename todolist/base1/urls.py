from django.urls import path
from .views import TaskList ,TaskDetail,TaskCreateView, TaskUpdate , TaskDeleteView ,CustomLoginView

from django.contrib.auth.views import LogoutView

urlpatterns = [  
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('', TaskList.as_view(), name='tasks'), #as_view is a method that trigger function inside the view suppose get request
     path('task/<int:pk>/', TaskDetail.as_view(), name='task'), #for primary key
     path('task-create/' , TaskCreateView.as_view(), name='task-create'),
     path('task-update/<int:pk>/' , TaskUpdate.as_view(), name='task-update'),
     path('task-delete/<int:pk>/', TaskDeleteView.as_view(), name='task-delete'),  


]
