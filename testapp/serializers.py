from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation
from rest_framework.exceptions import ValidationError

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = '__all__'

    def validate(self, data):
        """
        Check that num1 and num2 are provided and perform division check.
        """
        if 'num1' not in data or 'num2' not in data:
            raise ValidationError("Both num1 and num2 are required.")

        if data['operation'] == 'divide' and data['num2'] == 0:
            raise ValidationError("Division by zero is not allowed.")

        return data