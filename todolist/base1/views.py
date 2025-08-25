from django.shortcuts import render
from django.views.generic.list import ListView #class-based view that helps you automatically display a list of items (like tasks, posts, products) from your database 
from django.views.generic.detail import DetailView # display the details of a single object.
from django.views.generic.edit import CreateView , UpdateView , DeleteView # modify the data                                                   # create a form for a model and save the new object.
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin


from .models import Task
# Create your views here.

class CustomLoginView(LoginView):
     template_name = 'base1/login.html'
     fields='__all__'
     redirect_authenticated_user = True

     def get_success_url(self):
         return reverse_lazy('tasks') 
        



class TaskList( LoginRequiredMixin, ListView): # all the  functinality listview have and reflect here
    model = Task
    context_object_name = 'Task'

    def get_context_data(self, **kwargs):  # to get user specfic data 
        context = super().get_context_data(**kwargs)
        context['Task'] = context['Task'].filter(user=self.request.user)
        context['count'] = context['Task'].filter(complete=False).count()#if any item is not complete we can know the count of incomplete item
        return context


class TaskDetail( LoginRequiredMixin,DetailView):
    model = Task
    template_name = 'base1/task_detail.html' # your custom HTML file
    context_object_name = 'tasks'             # easy variable name for templates



class TaskCreateView(LoginRequiredMixin,CreateView):
    model = Task
    template_name = 'base1/task_form.html'
    fields = '__all__'
    success_url = reverse_lazy('tasks')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super(TaskCreateView , self).form.valid(form)


class TaskUpdate(LoginRequiredMixin,UpdateView):
    model = Task
    fields = '__all__'
    success_url = reverse_lazy('tasks')

class TaskDeleteView(LoginRequiredMixin,DeleteView):
    model = Task
    template_name = 'base1/task_confirm_delete.html'
    context_object_name = 'task' 
    success_url = reverse_lazy('tasks')#once we delete the task we need to redirect the user 



  

       
    
    
    
