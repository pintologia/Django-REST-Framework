from rest_framework.authtoken.views import obtain_auth_token
from user_app.api.views import registration_view, logout_view
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    
    # LOGIN/ we send a post request with the username and password, then we get the respective token
    path('login/', obtain_auth_token, name='login'), 
    path('register/', registration_view, name='register'),
    path('logout/', logout_view, name='logout'),
    
    
    #jwt
    # path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
]
