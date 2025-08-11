from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(['GET'])
def getData(request):
    emploee ={"id":"111","name":"shirisha","sal":50000}
    return Response(emploee)