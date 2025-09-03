from django.shortcuts import render
from django.http import HttpResponse
from myapp.models import DreamComesTrue
from .forms import DreamComesTrueForm
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import CreateView

# Create your views here.
def index(request):
    return render(request,"index.html",{})

def addnew(request):
    if request.method == "POST":
        ws = request.POST['website']
        mail = request.POST['mail']
        nm = request.POST['name']
        ph = request.POST['phonenumber']
        obj=DreamComesTrue(website=ws,mail=mail,name=nm,phonenumber=ph)
        obj.save()
        return render(request,"success.html")
    return render(request,"myform.html")

@csrf_exempt
def addnewPredef(request):
    form2 = DreamComesTrueForm()
    if request.method == "POST":
        import pdb;pdb.set_trace()
        form2 = DreamComesTrueForm(request.POST)
        if form2.is_valid():
            form2.save()
            return render(request,"success.html")
    return render(request,"myform2.html",{"form":form2})

class DRCreateView(CreateView):
    model=DreamComesTrue
    fields="__all__"
    template_name="myform.html"
    success_url="../success/"

def success(request):
    return render(request,"success.html")

def picturePg(request):
    return render(request,"picturePg.html",{})