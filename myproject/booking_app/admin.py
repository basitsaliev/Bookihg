from django.contrib import admin
from .models import County , UserProfile, City, Service, Hotel, Room, RoomImage, HotelImage, Review, Booking
from modeltranslation.admin import TranslationAdmin,TranslationInlineModelAdmin

@admin.register(County , City, Service,Review,Hotel,Room)
class ProductAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }
admin.site.register(UserProfile)
admin.site.register(Booking)
admin.site.register(HotelImage)
admin.site.register(RoomImage)
