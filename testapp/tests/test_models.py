from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_model_creation(self):
        """Test creating a Calculation model instance."""
        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='add',
            result=15.0
        )
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.0)
        self.assertIsNotNone(calculation.timestamp)

    def test_calculation_string_representation(self):
        """Test the __str__ method of the Calculation model."""
        calculation = Calculation.objects.create(
            num1=8.0,
            num2=2.0,
            operation='multiply',
            result=16.0
        )
        self.assertEqual(str(calculation), "8.0 multiply 2.0 = 16.0")

    def test_calculation_operation_choices(self):
        """Test the operation field choices."""
        calculation = Calculation(num1=5.0, num2=3.0, result=8.0)

        calculation.operation = 'add'
        calculation.save()
        self.assertEqual(calculation.operation, 'add')

        calculation.operation = 'subtract'
        calculation.save()
        self.assertEqual(calculation.operation, 'subtract')

        calculation.operation = 'multiply'
        calculation.save()
        self.assertEqual(calculation.operation, 'multiply')

        calculation.operation = 'divide'
        calculation.save()
        self.assertEqual(calculation.operation, 'divide')

    def test_calculation_invalid_operation(self):
        """Test that invalid operation raises an exception."""
        calculation = Calculation(num1=5.0, num2=3.0, result=8.0, operation='invalid')

        with self.assertRaises(ValidationError):
            calculation.full_clean() # Need to call full_clean for validation to run