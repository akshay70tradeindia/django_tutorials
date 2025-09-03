from django.urls import path
from . import views
from .views import DRCreateView

urlpatterns = [
    path("",views.index,name="index page"),
    path("addnew/",views.addnew,name="addnew"),
    path("addnewPredef/",views.addnewPredef,name="pre_defined_form"),
    path("add/",DRCreateView.as_view(),name="add"),
    path("success/",views.success,name="success"),
    path("picturePg/",views.picturePg,name="Picture_page"),
]

