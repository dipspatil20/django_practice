from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view

from .serializer import Serializer
from .models import Employee

# Create your views here.

@api_view(['POST', 'GET'])
def create_read(request):
    if request.method == 'POST':
        data = serializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(status=status.HTTP_201_CREATED)
        else:
            return Response(status=status.HTTP_201_CREATED)
    elif request.method == 'GET':
        record = Employee.objects.all()
        data = Serializer(record, many = True)
        return Response(data=data.data, status=status.HTTP_200_OK)
    else:
        return Response(status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','PATCH','DELETE'])
def read_update_delete(request,id):
    record = Employee.objects.get(id=id)
    if request.method == 'GET':
        data = Serializer(record)
        
    return Response()