from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from service.models import Users
from wscubetech.searializers import UsersSerializer  # ✅ Correct import

class UsersListAPIView(APIView):
    def get(self, request):
        users = Users.objects.all()
        serializer = UsersSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
