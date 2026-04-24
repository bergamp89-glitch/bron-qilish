from datetime import date

from django import forms

from .models import ContactMessage


class BookingForm(forms.Form):
    first_name = forms.CharField(
        max_length=100,
        label="Ism",
        widget=forms.TextInput(attrs={"placeholder": "Ismingiz"}),
    )
    last_name = forms.CharField(
        max_length=100,
        label="Familiya",
        widget=forms.TextInput(attrs={"placeholder": "Familiyangiz"}),
    )
    phone = forms.CharField(
        max_length=20,
        label="Telefon raqam",
        widget=forms.TextInput(attrs={"placeholder": "+998 90 123 45 67"}),
    )
    check_in = forms.DateField(
        label="Kelish sanasi",
        widget=forms.DateInput(attrs={"type": "date"}),
    )
    check_out = forms.DateField(
        label="Ketish sanasi",
        widget=forms.DateInput(attrs={"type": "date"}),
    )
    guests_count = forms.IntegerField(
        min_value=1,
        label="Mehmonlar soni",
        widget=forms.NumberInput(attrs={"placeholder": "Masalan: 2"}),
    )
    special_request = forms.CharField(
        required=False,
        label="Maxsus izoh",
        widget=forms.Textarea(attrs={"rows": 5, "placeholder": "Qo‘shimcha istaklaringiz..."}),
    )

    def __init__(self, *args, room=None, **kwargs):
        self.room = room
        super().__init__(*args, **kwargs)

    def clean_check_in(self):
        check_in = self.cleaned_data["check_in"]
        if check_in < date.today():
            raise forms.ValidationError("Kelish sanasi bugundan oldin bo‘lishi mumkin emas.")
        return check_in

    def clean(self):
        cleaned_data = super().clean()
        check_in = cleaned_data.get("check_in")
        check_out = cleaned_data.get("check_out")
        guests_count = cleaned_data.get("guests_count")

        if check_in and check_out and check_out <= check_in:
            raise forms.ValidationError("Ketish sanasi kelish sanasidan keyin bo‘lishi kerak.")

        if self.room and guests_count and guests_count > self.room.capacity:
            raise forms.ValidationError(f"Bu xonaga maksimum {self.room.capacity} ta mehmon joylashadi.")

        return cleaned_data


class AvailabilitySearchForm(forms.Form):
    check_in = forms.DateField(
        label="Kelish sanasi",
        widget=forms.DateInput(attrs={"type": "date"}),
    )
    check_out = forms.DateField(
        label="Ketish sanasi",
        widget=forms.DateInput(attrs={"type": "date"}),
    )
    guests_count = forms.IntegerField(
        min_value=1,
        label="Mehmonlar soni",
        widget=forms.NumberInput(attrs={"placeholder": "Mehmonlar soni"}),
    )

    def clean_check_in(self):
        check_in = self.cleaned_data["check_in"]
        if check_in < date.today():
            raise forms.ValidationError("Kelish sanasi bugundan oldin bo‘lmasligi kerak.")
        return check_in

    def clean(self):
        cleaned_data = super().clean()
        check_in = cleaned_data.get("check_in")
        check_out = cleaned_data.get("check_out")

        if check_in and check_out and check_out <= check_in:
            raise forms.ValidationError("Ketish sanasi kelish sanasidan keyin bo‘lishi kerak.")

        return cleaned_data


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Ismingiz"}),
            "email": forms.EmailInput(attrs={"placeholder": "Email manzilingiz"}),
            "subject": forms.TextInput(attrs={"placeholder": "Xabar mavzusi"}),
            "message": forms.Textarea(attrs={"rows": 6, "placeholder": "Xabaringizni yozing..."}),
        }