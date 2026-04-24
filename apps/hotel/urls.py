from django.urls import path

from . import views

app_name = "hotel"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about_page, name="about"),
    path("contact/", views.contact_page, name="contact"),
    path("rooms/", views.room_list, name="room_list"),
    path("rooms/<int:pk>/", views.room_detail, name="room_detail"),
    path("rooms/<int:pk>/book/", views.book_room, name="book_room"),
    path("booking/success/<int:booking_id>/", views.booking_success, name="booking_success"),
    path("search/", views.search_available_rooms, name="search_available_rooms"),
]