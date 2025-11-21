from .models import Hotel, Room
from django_filters import FilterSet

class HotelFilter(FilterSet):
    class Meta:
        model = Hotel
        fields = {
            'county': ['exact'],
            'city': ['exact'],
            'hotel_stars': ['exact'],
            'hotel_service': ['exact'],
        }


class RoomFilter(FilterSet):
    class Meta:
        model = Room
        fields = {
            'room_type': ['exact'],
            'room_status': ['exact'],
            'price': ['gt', 'lt'],
        }