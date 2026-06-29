from django.shortcuts import render
from myapp.models import * 
from myapp.serializer import * 
from rest_framework.response import Response 
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
# Create your views here.
@api_view(['GET'])
def Search(request):
    search=request.GET.get('search','')
    data = Category.objects.filter(name__icontains=search)
    per=CategorySerializer(data,many=True)
    return Response({"data":per.data})

@api_view(['POST'])
def Post(request):
    ser=CategorySerializer(data=request.data)
    if ser.is_valid():
        ser.save()
        return Response({"data":ser.data})
    else:
        return Response({"error":ser.errors})

@api_view(['GET'])
def Get(request):
    ser=Category.objects.all()
    se=CategorySerializer(ser,many=True)
    return Response({"data":se.data})

@api_view(['GET'])
def Ge(request,id):
    ser=Ctegory.objects.get(id=id)
    se=CategorySerializer(ser)
    return Response({"data":se.data})

@api_view(['GET'])
def Filter(request):
    name=request.GET.get('name')
    data = Category.objects.filter(name__icontains=name)
    serializer = CategorySerializer(data, many=True)

    return Response(serializer.data)