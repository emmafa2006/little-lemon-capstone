from django.test import TestCase
from rest_framework.test import APIClient
from django.contrib.auth.models import User
from .models import MenuItem
from rest_framework import status
from rest_framework.authtoken.models import Token
from django.utils import timezone
import datetime

class BasicAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='tester', password='testpass123')
        self.token = Token.objects.create(user=self.user)
        MenuItem.objects.create(name='Margherita', price='7.50')

    def test_menu_list_public(self):
        res = self.client.get('/api/menu/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)

    def test_registration_and_token(self):
        data = {'username': 'newo', 'email': 'newo@example.com', 'password': 'strongpass12'}
        res = self.client.post('/api/registration/', data, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertIn('token', res.data)
