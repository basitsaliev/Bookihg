from .models import County , City, Service, Hotel, Room, Review, RoomImage, HotelImage
from modeltranslation.translator import TranslationOptions,register

@register(County)
class CountyTranslationOptions(TranslationOptions):
    fields = ('country_name',)

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Service)
class ServiceTranslationOptions(TranslationOptions):
    fields = ('service_name',)

@register(Hotel)
class HotelTranslationOptions(TranslationOptions):
    fields = ('hotel_name','city','description',)

@register(Room)
class RoomTranslationOptions(TranslationOptions):
    fields = ('description',)

@register(Review)
class RoomTranslationOptions(TranslationOptions):
    fields = ('comment',)




