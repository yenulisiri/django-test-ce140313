from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_serializer_valid_data(self):
        """Test serializer with valid data."""
        data = {
            'num1': 20.0,
            'num2': 4.0,
            'operation': 'divide',
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_calculation_serializer_missing_num1(self):
        """Test serializer with missing num1."""
        data = {
            'num2': 4.0,
            'operation': 'divide',
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], 'Both num1 and num2 are required.')

    def test_calculation_serializer_missing_num2(self):
        """Test serializer with missing num2."""
        data = {
            'num1': 20.0,
            'operation': 'divide',
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], 'Both num1 and num2 are required.')

    def test_calculation_serializer_division_by_zero(self):
        """Test serializer with division by zero."""
        data = {
            'num1': 10.0,
            'num2': 0.0,
            'operation': 'divide',
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], 'Division by zero is not allowed.')

    def test_calculation_serializer_create(self):
        """Test serializer create method."""
        data = {
            'num1': 5.0,
            'num2': 2.0,
            'operation': 'add',
        }
        serializer = CalculationSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        calculation = serializer.save()
        self.assertEqual(calculation.num1, 5.0)
        self.assertEqual(calculation.num2, 2.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertIsNotNone(calculation.result)  # Result should be calculated in the view