from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculate_url = reverse('calculate')
        self.calculation_detail_url = reverse('calculation-detail', args=[1])

    def test_calculator_api_view_post_valid_data(self):
        """TC-006: Successful Form Submission with All Required Fields Filled"""
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': 'add',
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        self.assertEqual(Calculation.objects.get().result, 15.0)

    def test_calculator_api_view_post_invalid_operation(self):
        """TC-003: Verify Clear Error Message for Invalid Data Input in Form Field"""
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': 'invalid',
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Invalid operation')

    def test_calculator_api_view_post_missing_data(self):
        """TC-002: Verify Clear Error Message for Missing Required Form Field"""
        data = {
            'num1': 10.0,
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_calculator_api_view_post_division_by_zero(self):
        """TC-003: Verify Clear Error Message for Invalid Data Input in Form Field"""
        data = {
            'num1': 10.0,
            'num2': 0.0,
            'operation': 'divide',
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_calculator_api_view_get(self):
        """TC-007: Successful API Request"""
        Calculation.objects.create(num1=5.0, num2=2.0, operation='add', result=7.0)
        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['result'], 7.0)

    def test_calculation_detail_api_view_get_existing_calculation(self):
        """TC-007: Successful API Request (Detail View)"""
        calculation = Calculation.objects.create(num1=5.0, num2=2.0, operation='add', result=7.0)
        url = reverse('calculation-detail', args=[calculation.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 7.0)

    def test_calculation_detail_api_view_get_non_existing_calculation(self):
        """TC-004: Verify Clear Error Message for API Failure (Object Not Found)"""
        url = reverse('calculation-detail', args=[999])  # Non-existent ID
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculation_detail_api_view_delete_existing_calculation(self):
        """Test DELETE request."""
        calculation = Calculation.objects.create(num1=5.0, num2=2.0, operation='add', result=7.0)
        url = reverse('calculation-detail', args=[calculation.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_detail_api_view_delete_non_existing_calculation(self):
        """Test DELETE request for non existent object."""
        url = reverse('calculation-detail', args=[999])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculation_detail_api_view_put_valid_data(self):
      """Test PUT request with valid data"""
      calculation = Calculation.objects.create(num1=5.0, num2=2.0, operation='add', result=7.0)
      url = reverse('calculation-detail', args=[calculation.id])
      data = {
          'num1': 10.0,
          'num2': 3.0,
          'operation': 'multiply'
      }

      response = self.client.put(url, data, format='json')
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['num1'], 10.0)
      self.assertEqual(response.data['num2'], 3.0)
      self.assertEqual(response.data['operation'], 'multiply')
      self.assertEqual(response.data['result'], 30.0)  # Verify that result is calculated correctly

    def test_calculation_detail_api_view_put_invalid_data(self):
      """Test PUT request with invalid data (division by zero)"""
      calculation = Calculation.objects.create(num1=5.0, num2=2.0, operation='add', result=7.0)
      url = reverse('calculation-detail', args=[calculation.id])
      data = {
          'num1': 10.0,
          'num2': 0.0,
          'operation': 'divide'
      }

      response = self.client.put(url, data, format='json')
      self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
      self.assertIn('non_field_errors', response.data)

    def test_calculation_detail_api_view_put_non_existent_calculation(self):
        """Test PUT request for non existent object."""
        url = reverse('calculation-detail', args=[999])
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': 'add'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)