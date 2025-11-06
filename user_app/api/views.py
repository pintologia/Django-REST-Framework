from rest_framework.decorators import api_view
from user_app.api.serializers import ResgistrationSerializer
from rest_framework import status
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework_simplejwt.tokens import RefreshToken
#from user_app import models  # might be here even without using it for DRF token




#DRF Token
@api_view(['POST'])
def registration_view(request):

    if request.method == 'POST':
        serializer = ResgistrationSerializer(data=request.data)

        data ={}

        if serializer.is_valid():
            account = serializer.save()

            data['response'] = 'Registration Successfull'
            data['username'] = account.username
            data['email'] = account.email

            token = Token.objects.get(user=account).key
            data['token']=token

        else:
            data=serializer.errors

        return Response(data, status=status.HTTP_201_CREATED)


@api_view(['POST'])
def logout_view(request):

    if request.method == 'POST':
        request.user.auth_token.delete()
        return Response(status=status.HTTP_200_OK)


# JWT Token
# @api_view(['POST'])
# def registration_view(request):

#     if request.method == 'POST':
#         serializer = ResgistrationSerializer(data=request.data)

#         data = {}

#         if serializer.is_valid():
#             account = serializer.save()

#             data['response'] = 'Registration Successfull'
#             data['username'] = account.username
#             data['email'] = account.email

#             # jwt
#             refresh = RefreshToken.for_user(account)
#             data['token'] = {
#                 'refresh': str(refresh),
#                 'access': str(refresh.access_token)
#             } #Either we can create data['refresh], and data['access'] and send each, or do like this 

#         else:
#             data = serializer.errors

#         return Response(data)