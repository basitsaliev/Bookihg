from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework.fields import SerializerMethodField
from rest_framework_simplejwt.tokens import RefreshToken

from .admin import (UserProfile, County, City, Service,Hotel ,Room, RoomImage, HotelImage, Review, Booking)


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name','username', 'email', 'password','country']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class CountySerializer(serializers.ModelSerializer):
    class Meta:
        model = County
        fields = ['country_name']

class CountyProfileReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = County
        fields = ['country_image','country_name']

class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','first_name','last_name','user_image', 'user_role']

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileReviewSerializer(serializers.ModelSerializer):
    country = CountyProfileReviewSerializer()
    class Meta:
        model = UserProfile
        fields = ['first_name', 'user_image', 'country']



class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name','city_image']

class CityNameListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name',]

class HotelImageSerializer(serializers.ModelSerializer):
        class Meta:
            model = HotelImage
            fields = ['hotel_image']

class HotelListSerializer(serializers.ModelSerializer):
    city = CityNameListSerializer()
    hotel_images = HotelImageSerializer(many=True, read_only=True)
    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name', 'city', 'hotel_stars' , 'hotel_images']

class HotelCreteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'

class CityDetailSerializer(serializers.ModelSerializer):
    hotels = HotelListSerializer(many=True, read_only=True)
    class Meta:
        model = City
        fields = ['id','city_name','city_image','hotels']



class RoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id','room_number', 'price', 'room_type','room_status', 'description',]


class RoomCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'


class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImage
        fields = ['room_image']

class RoomDetailSerializer(serializers.ModelSerializer):
    room_images = RoomImageSerializer(many=True, read_only=True)
    class Meta:
        model = Room
        fields = ['id','room_number', 'price', 'room_type','room_status','room_images', 'description', ]

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format='%Y-%d-%m %H:%M')
    user = UserProfileReviewSerializer()
    class Meta:
        model = Review
        fields = ['user','comment','created_date']

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields ='__all__'

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_image','service_name']

class HotelDetailSerializer(serializers.ModelSerializer):
    city = CityNameListSerializer()
    county = CountySerializer()
    hotel_images = HotelImageSerializer(many=True, read_only=True)
    hotel_service = ServiceSerializer(many=True, read_only=True)
    hotel_rooms = RoomListSerializer(many=True, read_only=True)
    hotel_reviews = ReviewSerializer(many=True, read_only=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()

    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name', 'city', 'county',
                  'city', 'hotel_stars','street',
                  'postal_code','hotel_images', 'description','hotel_service', 'hotel_service', 'get_avg_rating','get_count_people','hotel_rooms', 'hotel_reviews']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating

    def get_count_people(self, obj):
        return obj.get_count_people()