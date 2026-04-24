from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db.models import Min
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AvailabilitySearchForm, BookingForm, ContactForm
from .models import (
    Booking,
    ContactMessage,
    Customer,
    Facility,
    FAQ,
    Feature,
    GalleryImage,
    HeroSection,
    Offer,
    Room,
    RoomType,
    Testimonial,
)


def home(request):
    hero = HeroSection.objects.filter(is_active=True).order_by("-updated_at").first()
    features = Feature.objects.filter(is_active=True).order_by("order", "id")
    facilities = Facility.objects.filter(is_active=True).order_by("order", "id")
    room_types = RoomType.objects.filter(is_active=True).order_by("order", "name")
    offers = Offer.objects.filter(is_active=True).order_by("order", "id")
    gallery_images = GalleryImage.objects.filter(is_active=True).order_by("order", "id")
    testimonials = Testimonial.objects.filter(is_active=True).order_by("order", "id")
    faqs = FAQ.objects.filter(is_active=True).order_by("order", "id")

    available_rooms_qs = (
        Room.objects.filter(is_active=True, is_available=True)
        .select_related("room_type")
        .prefetch_related("images")
    )

    featured_rooms = list(available_rooms_qs.filter(is_featured=True)[:6])
    if not featured_rooms:
        featured_rooms = list(available_rooms_qs[:6])

    context = {
        "hero": hero,
        "features": features,
        "facilities": facilities,
        "room_types": room_types,
        "offers": offers,
        "gallery_images": gallery_images,
        "testimonials": testimonials,
        "faqs": faqs,
        "featured_rooms": featured_rooms,
        "total_rooms": Room.objects.filter(is_active=True).count(),
        "available_rooms": available_rooms_qs.count(),
        "room_types_count": room_types.count(),
        "starting_price": Room.objects.filter(
            is_active=True,
            is_available=True,
        ).aggregate(min_price=Min("price_per_night"))["min_price"],
    }
    return render(request, "hotel/home.html", context)


def about_page(request):
    features = Feature.objects.filter(is_active=True).order_by("order", "id")
    facilities = Facility.objects.filter(is_active=True).order_by("order", "id")

    context = {
        "features": features,
        "facilities": facilities,
    }
    return render(request, "hotel/about.html", context)


def contact_page(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Xabaringiz muvaffaqiyatli yuborildi.")
            return redirect("hotel:contact")
    else:
        form = ContactForm()

    return render(request, "hotel/contact.html", {"form": form})


def room_list(request):
    rooms = (
        Room.objects.filter(is_active=True, is_available=True, room_type__is_active=True)
        .select_related("room_type")
        .prefetch_related("images")
    )
    room_types = RoomType.objects.filter(is_active=True).order_by("order", "name")

    selected_type = request.GET.get("type")
    selected_capacity = request.GET.get("capacity")
    min_price = request.GET.get("min_price")
    max_price = request.GET.get("max_price")
    sort = request.GET.get("sort")

    if selected_type:
        rooms = rooms.filter(room_type_id=selected_type)

    if selected_capacity:
        rooms = rooms.filter(capacity__gte=selected_capacity)

    if min_price:
        rooms = rooms.filter(price_per_night__gte=min_price)

    if max_price:
        rooms = rooms.filter(price_per_night__lte=max_price)

    if sort == "price_asc":
        rooms = rooms.order_by("price_per_night")
    elif sort == "price_desc":
        rooms = rooms.order_by("-price_per_night")
    elif sort == "capacity_asc":
        rooms = rooms.order_by("capacity")
    elif sort == "capacity_desc":
        rooms = rooms.order_by("-capacity")
    else:
        rooms = rooms.order_by("room_number")

    context = {
        "rooms": rooms,
        "room_types": room_types,
        "selected_type": selected_type,
        "selected_capacity": selected_capacity,
        "min_price": min_price,
        "max_price": max_price,
        "sort": sort,
    }
    return render(request, "hotel/rooms.html", context)


def room_detail(request, pk):
    room = get_object_or_404(
        Room.objects.filter(is_active=True, is_available=True)
        .select_related("room_type")
        .prefetch_related("images"),
        pk=pk,
    )

    related_rooms = (
        Room.objects.filter(
            is_active=True,
            is_available=True,
            room_type=room.room_type,
        )
        .exclude(pk=room.pk)
        .select_related("room_type")
        .prefetch_related("images")[:3]
    )

    context = {
        "room": room,
        "related_rooms": related_rooms,
    }
    return render(request, "hotel/room_detail.html", context)


def book_room(request, pk):
    room = get_object_or_404(
        Room.objects.filter(is_active=True, is_available=True)
        .select_related("room_type")
        .prefetch_related("images"),
        pk=pk,
    )

    if request.method == "POST":
        form = BookingForm(request.POST, room=room)

        if form.is_valid():
            data = form.cleaned_data

            customer = Customer.objects.filter(phone=data["phone"]).first()
            if customer:
                customer.first_name = data["first_name"]
                customer.last_name = data["last_name"]
                customer.save()
            else:
                customer = Customer.objects.create(
                    first_name=data["first_name"],
                    last_name=data["last_name"],
                    phone=data["phone"],
                )

            booking = Booking(
                customer=customer,
                room=room,
                check_in=data["check_in"],
                check_out=data["check_out"],
                guests_count=data["guests_count"],
                special_request=data["special_request"],
            )

            try:
                booking.save()
                return redirect("hotel:booking_success", booking_id=booking.id)
            except ValidationError as e:
                for error in e.messages:
                    form.add_error(None, error)
    else:
        form = BookingForm(room=room)

    context = {
        "room": room,
        "form": form,
    }
    return render(request, "hotel/booking.html", context)


def booking_success(request, booking_id):
    booking = get_object_or_404(
        Booking.objects.select_related("room", "room__room_type", "customer"),
        pk=booking_id,
    )

    context = {
        "booking": booking,
        "room": booking.room,
    }
    return render(request, "hotel/booking_success.html", context)


def search_available_rooms(request):
    form = AvailabilitySearchForm(request.GET or None)
    rooms = Room.objects.none()
    search_done = False

    if form.is_valid():
        search_done = True
        check_in = form.cleaned_data["check_in"]
        check_out = form.cleaned_data["check_out"]
        guests_count = form.cleaned_data["guests_count"]

        booked_room_ids = (
            Booking.objects.filter(
                check_in__lt=check_out,
                check_out__gt=check_in,
            )
            .exclude(status="cancelled")
            .values_list("room_id", flat=True)
        )

        rooms = (
            Room.objects.filter(
                is_active=True,
                is_available=True,
                capacity__gte=guests_count,
                room_type__is_active=True,
            )
            .exclude(id__in=booked_room_ids)
            .select_related("room_type")
            .prefetch_related("images")
            .order_by("room_number")
        )

    context = {
        "form": form,
        "rooms": rooms,
        "search_done": search_done,
    }
    return render(request, "hotel/search_results.html", context)