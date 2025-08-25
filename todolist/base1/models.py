from django.db import models
from django.contrib.auth.models import User #manages the authentication of the  user

# Create your models here.
class Task(models.Model):
    user= models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True) #one user to many relationship tasks can have
    #Cascade means all task deleted if user is deleted , null and balnk are flexible task can associted without a user
    title= models.CharField(max_length=200)
    description=models.TextField(null=True,blank=True)
    complete=models.BooleanField(default=False)
    Created=models.DateTimeField(auto_now_add=True)
    #store the date and time 

    def __str__(self):
        return self.title #displaye the task

    class Meta:
        ordering = ['complete'] #when the task completed send to the bottom of the list   


        
         