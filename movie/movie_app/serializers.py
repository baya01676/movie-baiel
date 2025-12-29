from .models import (Country,History,FavoriteItem,Favorite,ReviewLike,Review,Rating,
                    Actor,MovieFrame,MovieVideo,Movie,Directory,Genre,UserProfile, Category)
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username','password', 'first_name','age', 'phone_number')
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



class CountryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id','Country_name']


class CategoryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name']

class GenreNameSerializers(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['genre_name']


class CategoryDetailSerializers(serializers.ModelSerializer):
    genres = GenreNameSerializers(many=True,read_only = True)

    class Meta:
        model = Category
        fields = ['category_name','genres']


class HistorySerializers(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'

class FavoriteItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = FavoriteItem
        fields = '__all__'

class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class ReviewLikeSerializers(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = '__all__'

class UserProfileReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username','user_photo']

class UserProfileListSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','user_photo','username','status']

class UserProfileDetailSerializers(serializers.ModelSerializer):
    data_register = serializers.DateField(format('%d-%m-%Y'))

    class Meta:
        model = UserProfile
        fields = ['first_name','last_name','username','email',
                  'age','phone_number','user_photo','status','data_register']

class UserProfileNAmeSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['user_photo','username']

class ReviewSerializers(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format= '%d-%m-%Y %H:%M')
    user  = UserProfileNAmeSerializers()

    class Meta:
        model = Review
        fields = ['created_date','user','comment','parent']

class ReviewCreateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'



class UserProfileRatingSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name','last_name']

class RatingSerializers(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format= '%d-%m-%Y %H:%M')
    user = UserProfileRatingSerializers()

    class Meta:
        model = Rating
        fields = ['user','stars','created_date']


class RatingListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = ['stars', 'user', 'movie']

class ActorListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id','full_name']

class MovieListSerializers(serializers.ModelSerializer):
    year = serializers.DateField(format('%Y'))
    country = CountryListSerializers(many=True)
    genre = GenreNameSerializers(many=True)

    class Meta:
        model = Movie
        fields =['id','movie_poster','year','movie_name','country','genre','movie_status']

class ActorDetailSerializers(serializers.ModelSerializer):
    actors = MovieListSerializers(many=True,read_only=True)

    class Meta:
        model = Actor
        fields = ['full_name','Actor_photo','birth_date','bio','actors']

class MovieFrameSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieFrame
        fields = ['image']

class MovieVideoSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieVideo
        fields = ['video_name','video']


class DirectorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Directory
        fields = '__all__'

class DirectoryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Directory
        fields = ['id','full_name']


class DirectoryDetailSerializers(serializers.ModelSerializer):
    birth_date = serializers.DateField(format('%d-%m-%Y'))
    directory_movies = MovieListSerializers(many=True,read_only=True)

    class Meta:
        model = Directory
        fields = ['full_name','Directory_photo','bio','birth_date','directory_movies']

class MovieDetailSerializers(serializers.ModelSerializer):
    year = serializers.DateField(format = '%d-%m-%Y')
    country = CountryListSerializers(many=True)
    director = DirectorSerializers(many=True)
    genre = GenreNameSerializers(many=True)
    actory = ActorListSerializers(many=True)
    videos = MovieVideoSerializers(many=True,read_only=True)
    frames = MovieFrameSerializers(many=True,read_only=True)
    ratings = RatingSerializers(many=True,read_only=True)
    reviews = ReviewSerializers(many=True,read_only=True)
    avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = ['movie_name','year','slogan','country','director','genre',
                  'movie_type','movie_time','movie_poster','trailer'
                  ,'actory','movie_status','videos','frames','avg_rating','get_count_rating','ratings','reviews']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self,obj):
        return obj.get_count_rating()


class GenreListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id','genre_name']


class GenreDetailSerializers(serializers.ModelSerializer):
    genres_movies = MovieListSerializers(many=True,read_only=True)

    class Meta:
        model = Genre
        fields = ['genre_name','genres_movies']


class CountryDetailSerializer(serializers.ModelSerializer):
    countries = MovieListSerializers(many=True, read_only=True)

    class Meta:
        model = Country
        fields = ['Country_name', 'countries']