from rest_framework import serializers
from watchlist_app.models import WatchList, StreamPlatform, Review


class ReviewSerializer(serializers.ModelSerializer):
    review_user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Review
        exclude=['watchList']


class WatchListSerializer(serializers.ModelSerializer):
    platform = serializers.CharField(source='platform.name')
    #reviews = ReviewSerializer(many=True, read_only=True)
    
    # #method field
    # len_name=serializers.SerializerMethodField()

    # Representa instruções sobre a class principal
    class Meta:
        model = WatchList
        fields = '__all__'


class StreamPlatformSerializer(serializers.ModelSerializer):
    # watchlist = serializers.StringRelatedField(many=True, read_only=True) -> its going to use the __str__ define in the models
    # watchlist = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='movie-details')

    watchlist = WatchListSerializer(many=True, read_only=True)

    class Meta:
        model = StreamPlatform
        fields = '__all__'

# Model Serializer

    # #o DRF automaticamente procura um método chamado -> get_<nome_do_method_fields>
    # def get_len_name(self, object):
    #     return len(object.name)

    # #field_level
    # def validade_name(self, value):
    #     if len(value) < 2:
    #         raise serializers.ValidationError("Name is 2 short")
    #     return value
    # #ojbect level:
    # def validate(self, data):
    #     if data['name'] == data['description']:
    #         raise serializers.ValidationError('Title and desc cannot be equal')
    #     return data


# # Serializer.Serializer

# #validator
# def name_length(value):
#     if len(value) < 2:
#         raise serializers.ValidationError('Name 2 short')


# class WatchListSerializer(serializers.Serializer):
#     id= serializers.IntegerField(read_only=True)
#     name=serializers.CharField(validators=[name_length])
#     description=serializers.CharField()
#     active=serializers.BooleanField()


#     def create(self, validated_data):
#         return WatchList.objects.create(**validated_data)

#     def update(self, instance, validated_data):
#         instance.name= validated_data.get('name', instance.name)
#         instance.description=validated_data.get('description', instance.description)
#         instance.active=validated_data.get('active', instance.active)
#         instance.save()
#         return instance

#     #ojbect level:
#     def validate(self, data):
#         if data['name'] == data['description']:
#             raise serializers.ValidationError('Title and desc cannot be equal')
#         return data

    # field_level
    # def validade_name(self, value):
    #     if len(value) < 2:
    #         raise serializers.ValidationError("Name is 2 short")
    #     return value


# Serializers transformam objetos Python ↔ JSON,
# validam os dados recebidos e garantem que a comunicação entre o
# backend (Django) e o frontend / cliente seja segura e padronizada.


