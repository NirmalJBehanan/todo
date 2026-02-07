from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Task

# Create your views here.
def addTask(request):
    # this POST['task'] , task is the name in the input field of the form
    task = request.POST['task']
    Task.objects.create(task=task)
    #this home in the redirect ,in the urls.py in the project section, we give a name in the home/ url 
    #that name called to the view.py , and trigger the home funtion
    return redirect('home')
def mark_as_done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed= True
    task.save()
    return redirect('home')
def mark_as_undone(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed= False
    task.save()
    return redirect('home')
def edit_task(request,pk):
    get_task=get_object_or_404(Task,pk=pk)
    if request.method=='POST':             #THIS WORK WHEN THE POST REQUEST FROM THE FORM IN EDIT.HTML COMES
        new_task=request.POST['task']
        get_task.task=new_task
        get_task.save()
        return redirect('home')
    else:
        context={
            'get_task':get_task,
        }
    return render(request,'edit.html',context)

def delete_task(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.delete()
    return redirect('home')
