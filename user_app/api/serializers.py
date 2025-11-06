from django.contrib.auth.models import User
from rest_framework import serializers


class ResgistrationSerializer(serializers.ModelSerializer):
    password2=serializers.CharField(style={'input_type':'password'}, write_only=True)
    
    class Meta:
        model = User
        fields=['username', 'email', 'password', 'password2']
        extra_kwargs = {
            'password' : {'write_only': True}
        }
        
    #esse metódo está a ser chamado pela registration_view 
    def save(self):
        
        password = self.validated_data['password']
        password2 = self.validated_data['password2']
        
        
        if password != password2:
            raise serializers.ValidationError({'error':'Password and password2 does not match'})
        
        if User.objects.filter(email = self.validated_data['email']).exists():
            raise serializers.ValidationError({'error': 'Email already exists'})
        
        account = User(
            email = self.validated_data['email'], 
            username = self.validated_data['username'])
        account.set_password(password)
        account.save()
        
        return account
      
        
#validated_data        
# validated_data é um dicionário com os dados que passaram por toda a validação do serializer 
# — prontos e seguros para serem usados no banco de dados.


#Accout
# O account é o objeto User sendo realmente criado e salvo no banco dentro do serializer.
# A view só chama serializer.save(), mas quem cria o usuário de verdade é o serializer.


#save()
# Aqui, o save() é personalizado porque você não pode salvar a senha diretamente 
# (precisa de set_password()).