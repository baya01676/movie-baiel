from .models import (Category,Genre,Country,Directory,Actor,Movie,MovieVideo)
from modeltranslation.translator import TranslationOptions,register

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)


@register(Genre)
class GenreTranslationOptions(TranslationOptions):
    fields = ('genre_name',)

@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('Country_name',)


@register(Directory)
class DirectoryTranslationOptions(TranslationOptions):
    fields = ('full_name','bio')

@register(Actor)
class ActorTranslationOptions(TranslationOptions):
    fields = ('full_name','bio')

@register(Movie)
class MovieTranslationOptions(TranslationOptions):
    fields = ('movie_name','slogan','movie_type')

@register(MovieVideo)
class MovieVideoTranslationOptions(TranslationOptions):
    fields = ('video_name',)




