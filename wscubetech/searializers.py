from rest_framework import serializers
from service.models import Users

class UsersSerializer(serializers.ModelSerializer):  # ✅ Capital 'S'
    class Meta:
        model = Users
        fields = '__all__'  # ✅ Not '_all_'
