from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
import kociemba

@api_view(['POST'])
def solve_cube(request):
    state = request.data.get('state')
    try:
        solution = kociemba.solve(state)
        return Response({'solution': solution})
    except Exception as e:
        return Response({'error': str(e)}, status=400)
