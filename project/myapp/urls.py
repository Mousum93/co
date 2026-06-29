from django.urls import path 
from myapp.views import * 

urlpatterns =[
    path('search/',Search,name="search"),
    path('post/',Post,name="post"),
    path('get/',Get,name="get"),
    path('ge/<int:id>/',Ge,name="ge"),
    path('filter/',Filter,name="filter"),
]