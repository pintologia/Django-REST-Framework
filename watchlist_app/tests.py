from django.contrib.auth.models import User
from django.urls import reverse

from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token

from watchlist_app.api import serializers
from watchlist_app import models


class StreamPlatformTesteCase(APITestCase):
    
    def setUp(self):
        self.user = User.objects.create_user(username="example", password="passwor@d123")
        self.token = Token.objects.get(user__username=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        
        #since we cannot add a platform via post, lets create one localy
        self.stream = models.StreamPlatform.objects.create(name='Netflix', about='Nice', website='https://www.netflix.com')

    def test_streamplatform_create(self):
        data = {
            "name": "Netflix",
            "about": "A nice platform",
            "website": "https://www.netflix.com"
        }
        #we use -list in the reverse cause in urls.py is a router
        response = self.client.post(reverse('streams-list'), data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
    def test_streamplatform_list(self):
        response = self.client.get(reverse('streams-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_streamplatform_sing(self):
        response = self.client.get(reverse('streams-detail', args=(self.stream.id,))) #-> estamos a enviar o args em forma de tupla... daí a virgula
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        #Em Python, (x,) é uma tupla com um único elemento
        
    # def test_streamplatform_upd():
    #     ...
        
    # def test_streamplatform_del():
    #     ...
        

class WatchlistTestCase(APITestCase):
    
    def setUp(self):
        self.user = User.objects.create_user(username="example", password="passwor@d123")
        self.token = Token.objects.get(user__username=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        
        #since we cannot add a platform via post, lets create one localy
        self.stream = models.StreamPlatform.objects.create(name='Netflix', about='Nice', website='https://www.netflix.com')
        self.watchlist = models.WatchList.objects.create(platform=self.stream, title='Nice', description='Good', active=True)
        
    
    def test_watchlist_create(self):
        data = {
            "platform": self.stream,
            "title": "Batman",
            "description": "The best",
            "active":True
        }
        response = self.client.post(reverse('movie-list'), data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_watchlist_list(self):
        response= self.client.get(reverse('movie-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_watchlist_detail(self):
        response= self.client.get(reverse('movie-details',  args=(self.watchlist.id,)))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        

class ReviewTestCase(APITestCase):
    
    def setUp(self):
        self.user = User.objects.create_user(username="example", password="passwor@d123")
        self.token = Token.objects.get(user__username=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        
        #since we cannot add a platform via post, lets create one localy
        self.stream = models.StreamPlatform.objects.create(name='Netflix', about='Nice', website='https://www.netflix.com')
        self.watchlist = models.WatchList.objects.create(platform=self.stream, title='Nice', description='Good', active=True)
        
        #para poder testar o update review, precisamos criar um manualmente, mas ao momento que vamos criar um manualmente, 
        # já existe um review criado, no test create review.. então vamos criar também mais um movie
        self.watchlist2 = models.WatchList.objects.create(platform=self.stream, title='Nice', description='Good', active=True)
        self.review = models.Review.objects.create(review_user=self.user, rating=5, description='Good', watchList=self.watchlist2, active=True)
        
        
        
    def test_review_create(self):
        data={
            "review_user":self.user,
            "rating":5,
            "description":"Good movie",
            "watchlist":self.watchlist,
            "active":True          
        }
        response= self.client.post(reverse('review-create', args=(self.watchlist.id,)), data) #-> the id, cause our URL requires an movie id
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
        #so we can test the case for not reviewing same movie twice
        response= self.client.post(reverse('review-create', args=(self.watchlist.id,)), data) 
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        
    
    def test_review_create_unauth(self):
        data={
            "review_user":self.user,
            "rating":5,
            "description":"Good movie - update",
            "watchlist":self.watchlist,
            "active":True          
        }
        self.client.force_authenticate(user=None)
        response= self.client.post(reverse('review-create', args=(self.watchlist.id,)), data) #-> the id, cause our URL requires an movie id
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        
    def test_review_update(self):
        data={
            "review_user":self.user,
            "rating":4,
            "description":"Good movie",
            "watchlist":self.watchlist,
            "active":True          
        }
        response=self.client.put(reverse('review-detail', args=(self.review.id,)), data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        
    def test_review_user(self):
        response=self.client.get('/watch/review/?username' + self.user.username)
        self.assertEqual(response.status_code, status.HTTP_200_OK)