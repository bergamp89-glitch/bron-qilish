from django.contrib import admin
from django.utils.html import format_html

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
    RoomImage,
    RoomType,
    SiteSettings,
    Testimonial,
)


class RoomImageInline(admin.TabularInline):
    model = RoomImage
    extra = 4
    fields = ("image", "alt_text", "order")
    ordering = ("order", "id")


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ("site_name", "phone", "email", "is_active", "updated_at")
    list_editable = ("is_active",)
    search_fields = ("site_name", "phone", "email", "address")
    readonly_fields = ("created_at", "updated_at")


@admin.register(HeroSection)
class HeroSectionAdmin(admin.ModelAdmin):
    list_display = ("title", "badge_text", "is_active", "updated_at")
    list_editable = ("is_active",)
    search_fields = ("title", "badge_text", "subtitle")
    readonly_fields = ("created_at", "updated_at")


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ("title", "icon_text", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("title", "description")
    list_filter = ("is_active",)
    ordering = ("order", "id")


@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = ("title", "icon", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("title", "description")
    list_filter = ("is_active",)
    ordering = ("order", "id")


@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("name", "description", "slug")
    list_filter = ("is_active",)
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("order", "name")


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = (
        "room_number",
        "title",
        "room_type",
        "price_per_night",
        "capacity",
        "rating",
        "is_available",
        "is_featured",
        "is_popular",
        "is_active",
    )
    list_editable = (
        "rating",
        "is_available",
        "is_featured",
        "is_popular",
        "is_active",
    )
    list_filter = (
        "room_type",
        "is_available",
        "is_featured",
        "is_popular",
        "is_active",
        "has_wifi",
        "has_breakfast",
        "has_ac",
        "has_tv",
        "has_bathroom",
        "has_balcony",
    )
    search_fields = (
        "room_number",
        "title",
        "description",
        "bed_type",
        "floor",
        "slug",
    )
    prepopulated_fields = {"slug": ("title", "room_number")}
    readonly_fields = ("created_at", "updated_at", "image_preview")
    inlines = [RoomImageInline]
    ordering = ("room_number",)

    fieldsets = (
        ("Asosiy ma'lumotlar", {
            "fields": (
                "room_type",
                "room_number",
                "title",
                "slug",
                "description",
            )
        }),
        ("Narx va sig'im", {
            "fields": (
                "price_per_night",
                "capacity",
                "rating",
                "size_m2",
                "bed_type",
                "floor",
            )
        }),
        ("Qulayliklar", {
            "fields": (
                "has_wifi",
                "has_breakfast",
                "has_ac",
                "has_tv",
                "has_bathroom",
                "has_balcony",
            )
        }),
        ("Rasm", {
            "fields": (
                "image",
                "image_preview",
            )
        }),
        ("Holatlar", {
            "fields": (
                "is_available",
                "is_featured",
                "is_popular",
                "is_active",
            )
        }),
        ("Vaqt", {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:120px;height:80px;object-fit:cover;border-radius:8px;" />',
                obj.image.url
            )
        return "Rasm yo‘q"

    image_preview.short_description = "Asosiy rasm preview"


@admin.register(RoomImage)
class RoomImageAdmin(admin.ModelAdmin):
    list_display = ("room", "order", "image_preview", "created_at")
    list_editable = ("order",)
    list_filter = ("room",)
    search_fields = ("room__title", "room__room_number", "alt_text")
    ordering = ("room", "order", "id")
    readonly_fields = ("created_at", "image_preview")

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:110px;height:70px;object-fit:cover;border-radius:8px;" />',
                obj.image.url
            )
        return "Rasm yo‘q"

    image_preview.short_description = "Preview"


@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ("title", "badge_text", "theme", "order", "is_active")
    list_editable = ("theme", "order", "is_active")
    search_fields = ("title", "description", "badge_text")
    list_filter = ("theme", "is_active")
    ordering = ("order", "id")


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("title", "layout_type", "order", "is_active", "image_preview")
    list_editable = ("layout_type", "order", "is_active")
    list_filter = ("layout_type", "is_active")
    search_fields = ("title",)
    ordering = ("order", "id")
    readonly_fields = ("image_preview",)

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:110px;height:70px;object-fit:cover;border-radius:8px;" />',
                obj.image.url
            )
        return "Rasm yo‘q"

    image_preview.short_description = "Preview"


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("full_name", "city", "rating", "order", "is_active")
    list_editable = ("rating", "order", "is_active")
    search_fields = ("full_name", "city", "comment")
    list_filter = ("is_active",)
    ordering = ("order", "id")


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("question", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("question", "answer")
    list_filter = ("is_active",)
    ordering = ("order", "id")


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "phone", "created_at")
    search_fields = ("first_name", "last_name", "phone")
    ordering = ("-created_at",)
    readonly_fields = ("created_at",)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "room",
        "check_in",
        "check_out",
        "guests_count",
        "total_price",
        "status",
        "created_at",
    )
    list_editable = ("status",)
    list_filter = (
        "status",
        "check_in",
        "check_out",
        "created_at",
        "room__room_type",
    )
    search_fields = (
        "customer__first_name",
        "customer__last_name",
        "customer__phone",
        "room__title",
        "room__room_number",
        "staff_note",
    )
    ordering = ("-created_at",)
    readonly_fields = ("total_price", "created_at", "updated_at")

    fieldsets = (
        ("Bron ma'lumotlari", {
            "fields": (
                "customer",
                "room",
                "check_in",
                "check_out",
                "guests_count",
                "special_request",
            )
        }),
        ("Holat", {
            "fields": (
                "status",
                "staff_note",
                "total_price",
            )
        }),
        ("Vaqt", {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "is_read", "sent_at")
    list_editable = ("is_read",)
    list_filter = ("is_read", "sent_at")
    search_fields = ("name", "email", "subject", "message")
    ordering = ("-sent_at",)
    readonly_fields = ("sent_at",)