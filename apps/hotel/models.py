from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import models
from django.utils.text import slugify


class SiteSettings(models.Model):
    site_name = models.CharField(max_length=150, verbose_name="Sayt nomi")
    site_tagline = models.CharField(max_length=255, blank=True, verbose_name="Qisqa shior")
    logo = models.ImageField(upload_to="site/", blank=True, null=True, verbose_name="Logo")

    phone = models.CharField(max_length=20, verbose_name="Asosiy telefon")
    secondary_phone = models.CharField(max_length=20, blank=True, verbose_name="Qo‘shimcha telefon")
    email = models.EmailField(blank=True, verbose_name="Email")
    address = models.CharField(max_length=255, blank=True, verbose_name="Manzil")
    working_hours = models.CharField(max_length=255, blank=True, verbose_name="Ish vaqti")

    telegram_url = models.URLField(blank=True, verbose_name="Telegram havola")
    instagram_url = models.URLField(blank=True, verbose_name="Instagram havola")
    facebook_url = models.URLField(blank=True, verbose_name="Facebook havola")
    youtube_url = models.URLField(blank=True, verbose_name="YouTube havola")

    footer_text = models.TextField(blank=True, verbose_name="Footer matni")
    copyright_text = models.CharField(max_length=255, blank=True, verbose_name="Copyright matni")

    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Sayt sozlamasi"
        verbose_name_plural = "Sayt sozlamalari"
        ordering = ["-updated_at"]

    def __str__(self):
        return self.site_name


class HeroSection(models.Model):
    badge_text = models.CharField(max_length=100, blank=True, verbose_name="Badge matni")
    title = models.CharField(max_length=255, verbose_name="Asosiy sarlavha")
    subtitle = models.TextField(blank=True, verbose_name="Pastki matn")
    background_image = models.ImageField(upload_to="hero/", blank=True, null=True, verbose_name="Fon rasmi")

    primary_button_text = models.CharField(max_length=100, blank=True, verbose_name="1-tugma matni")
    primary_button_url = models.CharField(max_length=255, blank=True, verbose_name="1-tugma havolasi")
    secondary_button_text = models.CharField(max_length=100, blank=True, verbose_name="2-tugma matni")
    secondary_button_url = models.CharField(max_length=255, blank=True, verbose_name="2-tugma havolasi")

    guest_rating = models.CharField(max_length=50, blank=True, verbose_name="Mehmon reytingi")
    support_text = models.CharField(max_length=50, blank=True, verbose_name="Support matni")
    comfort_text = models.CharField(max_length=50, blank=True, verbose_name="Comfort matni")

    is_active = models.BooleanField(default=True, verbose_name="Faol")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Hero bo‘limi"
        verbose_name_plural = "Hero bo‘limlari"
        ordering = ["-updated_at"]

    def __str__(self):
        return self.title


class Feature(models.Model):
    title = models.CharField(max_length=150, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="Tavsif")
    icon_text = models.CharField(max_length=50, blank=True, verbose_name="Ikon/raqam matni")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Afzallik"
        verbose_name_plural = "Afzalliklar"
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class Facility(models.Model):
    title = models.CharField(max_length=150, verbose_name="Nomi")
    description = models.TextField(verbose_name="Tavsif")
    icon = models.CharField(max_length=50, blank=True, verbose_name="Emoji yoki ikon")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Qulaylik"
        verbose_name_plural = "Qulayliklar"
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class RoomType(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Xona turi")
    slug = models.SlugField(max_length=120, unique=True, blank=True, verbose_name="Slug")
    description = models.TextField(blank=True, null=True, verbose_name="Tavsif")
    image = models.ImageField(upload_to="room_types/", blank=True, null=True, verbose_name="Rasm")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Xona turi"
        verbose_name_plural = "Xona turlari"
        ordering = ["order", "name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Room(models.Model):
    room_type = models.ForeignKey(
        RoomType,
        on_delete=models.CASCADE,
        related_name="rooms",
        verbose_name="Xona turi",
    )
    room_number = models.CharField(max_length=20, unique=True, verbose_name="Xona raqami")
    title = models.CharField(max_length=150, verbose_name="Xona nomi")
    slug = models.SlugField(max_length=170, unique=True, blank=True, verbose_name="Slug")

    price_per_night = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Bir kechalik narx",
    )
    capacity = models.PositiveIntegerField(verbose_name="Sig‘im")
    description = models.TextField(blank=True, null=True, verbose_name="Tavsif")

    rating = models.DecimalField(max_digits=2, decimal_places=1, default=4.5, verbose_name="Reyting")
    size_m2 = models.PositiveIntegerField(blank=True, null=True, verbose_name="Maydoni (m²)")
    bed_type = models.CharField(max_length=100, blank=True, verbose_name="Yotoq turi")
    floor = models.CharField(max_length=50, blank=True, verbose_name="Qavat")

    has_wifi = models.BooleanField(default=True, verbose_name="Wi-Fi bor")
    has_breakfast = models.BooleanField(default=False, verbose_name="Nonushta bor")
    has_ac = models.BooleanField(default=True, verbose_name="Konditsioner bor")
    has_tv = models.BooleanField(default=False, verbose_name="TV bor")
    has_bathroom = models.BooleanField(default=True, verbose_name="Hammom bor")
    has_balcony = models.BooleanField(default=False, verbose_name="Balkon bor")

    image = models.ImageField(upload_to="rooms/", blank=True, null=True, verbose_name="Asosiy rasm")

    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    is_featured = models.BooleanField(default=False, verbose_name="Featured")
    is_popular = models.BooleanField(default=False, verbose_name="Popular")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")

    class Meta:
        verbose_name = "Xona"
        verbose_name_plural = "Xonalar"
        ordering = ["room_number"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.title}-{self.room_number}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.room_number} - {self.title}"


class RoomImage(models.Model):
    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Xona",
    )
    image = models.ImageField(upload_to="rooms/gallery/", verbose_name="Rasm")
    alt_text = models.CharField(max_length=150, blank=True, null=True, verbose_name="Rasm matni")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Xona rasmi"
        verbose_name_plural = "Xona rasmlari"
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.room.title} - rasm"


class Offer(models.Model):
    THEME_CHOICES = [
        ("light", "Light"),
        ("dark", "Dark"),
        ("gold", "Gold"),
    ]

    title = models.CharField(max_length=150, verbose_name="Taklif nomi")
    badge_text = models.CharField(max_length=100, blank=True, verbose_name="Badge matni")
    description = models.TextField(verbose_name="Tavsif")

    button_text = models.CharField(max_length=100, blank=True, verbose_name="Tugma matni")
    button_url = models.CharField(max_length=255, blank=True, verbose_name="Tugma havolasi")

    extra_text_1 = models.CharField(max_length=100, blank=True, verbose_name="Qo‘shimcha matn 1")
    extra_text_2 = models.CharField(max_length=100, blank=True, verbose_name="Qo‘shimcha matn 2")

    theme = models.CharField(max_length=20, choices=THEME_CHOICES, default="light", verbose_name="Ko‘rinish")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Maxsus taklif"
        verbose_name_plural = "Maxsus takliflar"
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class GalleryImage(models.Model):
    LAYOUT_CHOICES = [
        ("normal", "Normal"),
        ("large", "Large"),
        ("wide", "Wide"),
    ]

    title = models.CharField(max_length=150, blank=True, verbose_name="Sarlavha")
    image = models.ImageField(upload_to="gallery/", verbose_name="Rasm")
    layout_type = models.CharField(
        max_length=20,
        choices=LAYOUT_CHOICES,
        default="normal",
        verbose_name="Joylashuv turi",
    )
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Gallery rasmi"
        verbose_name_plural = "Gallery rasmlari"
        ordering = ["order", "id"]

    def __str__(self):
        return self.title or f"Gallery {self.id}"


class Testimonial(models.Model):
    full_name = models.CharField(max_length=150, verbose_name="To‘liq ism")
    city = models.CharField(max_length=100, blank=True, verbose_name="Shahar")
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=5.0, verbose_name="Reyting")
    comment = models.TextField(verbose_name="Fikr")
    image = models.ImageField(upload_to="testimonials/", blank=True, null=True, verbose_name="Rasm")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Mijoz fikri"
        verbose_name_plural = "Mijoz fikrlari"
        ordering = ["order", "id"]

    def __str__(self):
        return self.full_name


class FAQ(models.Model):
    question = models.CharField(max_length=255, verbose_name="Savol")
    answer = models.TextField(verbose_name="Javob")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "FAQ"
        verbose_name_plural = "FAQ"
        ordering = ["order", "id"]

    def __str__(self):
        return self.question


class Customer(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Ism")
    last_name = models.CharField(max_length=100, verbose_name="Familiya")
    phone = models.CharField(max_length=20, db_index=True, verbose_name="Telefon")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")

    class Meta:
        verbose_name = "Mijoz"
        verbose_name_plural = "Mijozlar"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Booking(models.Model):
    STATUS_CHOICES = [
        ("pending", "Kutilmoqda"),
        ("contacted", "Bog‘lanildi"),
        ("confirmed", "Tasdiqlangan"),
        ("cancelled", "Bekor qilingan"),
        ("completed", "Yakunlangan"),
    ]

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="bookings",
        verbose_name="Mijoz",
    )
    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name="bookings",
        verbose_name="Xona",
    )
    check_in = models.DateField(verbose_name="Kelish sanasi")
    check_out = models.DateField(verbose_name="Ketish sanasi")
    guests_count = models.PositiveIntegerField(verbose_name="Mehmonlar soni")
    special_request = models.TextField(blank=True, null=True, verbose_name="Maxsus izoh")

    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name="Umumiy narx")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending", verbose_name="Holati")
    staff_note = models.TextField(blank=True, null=True, verbose_name="Xodim izohi")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")

    class Meta:
        verbose_name = "Bron"
        verbose_name_plural = "Bronlar"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.customer} | {self.room} | {self.check_in} - {self.check_out}"

    def clean(self):
        if self.check_in and self.check_out and self.check_out <= self.check_in:
            raise ValidationError("Ketish sanasi kelish sanasidan keyin bo‘lishi kerak.")

        if self.room and self.guests_count and self.guests_count > self.room.capacity:
            raise ValidationError(f"Bu xonaga maksimum {self.room.capacity} ta mehmon joylashadi.")

        if self.room and self.check_in and self.check_out:
            overlapping_bookings = (
                Booking.objects.filter(
                    room=self.room,
                    check_in__lt=self.check_out,
                    check_out__gt=self.check_in,
                )
                .exclude(pk=self.pk)
                .exclude(status="cancelled")
            )
            if overlapping_bookings.exists():
                raise ValidationError("Bu xona tanlangan sanalarda allaqachon band qilingan.")

    def save(self, *args, **kwargs):
        self.full_clean()
        nights = (self.check_out - self.check_in).days
        self.total_price = Decimal(nights) * self.room.price_per_night
        super().save(*args, **kwargs)


class ContactMessage(models.Model):
    name = models.CharField(max_length=150, verbose_name="Ism")
    email = models.EmailField(verbose_name="Email")
    subject = models.CharField(max_length=200, verbose_name="Mavzu")
    message = models.TextField(verbose_name="Xabar")
    is_read = models.BooleanField(default=False, verbose_name="O‘qilgan")
    sent_at = models.DateTimeField(auto_now_add=True, verbose_name="Yuborilgan vaqt")

    class Meta:
        verbose_name = "Aloqa xabari"
        verbose_name_plural = "Aloqa xabarlari"
        ordering = ["-sent_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"