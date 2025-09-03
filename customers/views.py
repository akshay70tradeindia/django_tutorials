from django.shortcuts import render

# Create your views here.
def index(request):
    title = "Customer relationship management CRM"
    task_list = ["task1","task2","task3","task4"]
    return render(request,"customerindex.html",{"title":title,"task_list":task_list})
