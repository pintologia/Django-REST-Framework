from django.contrib.auth.models import User
from django.urls import reverse

from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token


class RegisterTestCase(APITestCase):
    
    #all function in, must start with test_
    def test_register(self):
        data={
            "username":"testcase",
            "email":"test@example.com",
            "password":"passwor@d123",
            "password2":"passwor@d123"
        }
        response= self.client.post(reverse('register'), data) #reverse helps us call the url by the name
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
        
class LoginLogoutTestcase(APITestCase):
    
    #the setup class runs before our test_Login, test_Logout
    def setUp(self):
        self.user = User.objects.create_user(username="example", password="passwor@d123") #first we create the user
    
    def test_login(self):
        data={
            "username":"example",
            "password":"passwor@d123"
        }
        response=self.client.post(reverse('login'), data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_logout(self):
        self.token = Token.objects.get(user__username='example')
        #pass the information through credentials
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        response = self.client.post(reverse('logout'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)