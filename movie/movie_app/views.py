from .models import  (Country,History,FavoriteItem,Favorite,ReviewLike,Review,
                    Rating,Actor,MovieFrame,MovieVideo,Movie,Directory,Genre,UserProfile,Category)
from .serializers import (CountryListSerializers,CountryDetailSerializer,
                          HistorySerializers, FavoriteSerializers, FavoriteItemSerializers,
                          ReviewSerializers, ReviewLikeSerializers,UserRegisterSerializer,UserLoginSerializer,
                          RatingSerializers, ActorListSerializers,ActorDetailSerializers,
                          MovieFrameSerializers,RatingListSerializers,ReviewCreateSerializers,
 MovieVideoSerializers, MovieListSerializers,MovieDetailSerializers, DirectoryListSerializers,DirectoryDetailSerializers,
                          GenreListSerializers,GenreDetailSerializers, UserProfileListSerializers, UserProfileDetailSerializers,
                          CategoryListSerializers,CategoryDetailSerializers)
from rest_framework import viewsets,generics,permissions,status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
from .pagination import MovieListPagination,CategoryListPagination,GenreListPagination
from .permissions import UserStatusPermissions,CreatePermissions
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class LoginView(TokenObtainPairView):
    serializer_class = UserLoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class CountryListAPView(generics.ListAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryListSerializers


class CountryDetailAPView(generics.RetrieveAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryDetailSerializer


class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryListSerializers
    pagination_class = CategoryListPagination

class CategoryDetailAPIView(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryDetailSerializers

class HistoryViewSet(viewsets.ModelViewSet):
    queryset = History.objects.all()
    serializer_class = HistorySerializers

class FavoriteItemViewSet(viewsets.ModelViewSet):
    queryset = FavoriteItem.objects.all()
    serializer_class = FavoriteItemSerializers

class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializers

class ReviewLikeViewSet(viewsets.ModelViewSet):
    queryset = ReviewLike.objects.all()
    serializer_class = ReviewLikeSerializers

class ReviewCreateAPIView(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewCreateSerializers
    permission_classes = [permissions.IsAuthenticated, CreatePermissions]

class RatingListCreateAPIView(generics.CreateAPIView):
    queryset = Rating.objects.all()
    serializer_class = RatingListSerializers
    permission_classes = [permissions.IsAuthenticated,CreatePermissions]


class ActorListAPIView(generics.ListAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorListSerializers

class ActorDetailAPIView(generics.RetrieveAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorDetailSerializers

class MovieFrameViewSet(viewsets.ModelViewSet):
    queryset = MovieFrame.objects.all()
    serializer_class = MovieFrameSerializers

class MovieVideoViewSet(viewsets.ModelViewSet):
    queryset = MovieVideo.objects.all()
    serializer_class = MovieVideoSerializers

class MovieListAPIView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieListSerializers
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_fields = ['country', 'genre', 'movie_status', 'actory']
    search_fields = ['movie_name']
    ordering_fields = ['year']
    permission_classes = [permissions.IsAuthenticated]


class MovieDetailAPIView(generics.RetrieveAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieDetailSerializers
    pagination_class = MovieListPagination
    permission_classes = [permissions.IsAuthenticated,UserStatusPermissions]

class DirectorListAPIView(generics.ListAPIView):
    queryset = Directory.objects.all()
    serializer_class = DirectoryListSerializers


class DirectorDetailAPIView(generics.RetrieveAPIView):
    queryset = Directory.objects.all()
    serializer_class = DirectoryDetailSerializers

class GenreListAPIView(generics.ListAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreListSerializers
    pagination_class = GenreListPagination


class GenreDetailAPIView(generics.RetrieveAPIView):
    queryset = Genre.objects.all()
    serializer_class =GenreDetailSerializers


class UserProfileListAPIView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class =UserProfileListSerializers

    def get_queryset(self):
     return UserProfile.objects.filter(id = self.request.user.id)


class UserProfileDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = UserProfile.objects.all()
    serializer_class =UserProfileDetailSerializers

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)