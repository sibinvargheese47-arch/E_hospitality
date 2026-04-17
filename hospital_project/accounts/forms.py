from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import User


class LoginForm(forms.Form):
    role = forms.ChoiceField(
        choices=[('patient', 'Patient'), ('admin', 'Admin'), ('doctor', 'Doctor')],
        widget=forms.HiddenInput()
    )
    username = forms.EmailField(
        label='Email / Username',
        widget=forms.EmailInput(attrs={
            'class': 'finput',
            'id': 'l-user',
            'placeholder': 'Enter your email',
            'autocomplete': 'username',
        })
    )
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'class': 'finput',
            'id': 'l-pass',
            'placeholder': 'Enter your password',
            'autocomplete': 'current-password',
        })
    )


class UserCreationAdminForm(forms.ModelForm):
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Confirm Password', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'role', 'phone', 'date_of_birth']

    def clean_password2(self):
        p1 = self.cleaned_data.get('password1')
        p2 = self.cleaned_data.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Passwords don't match")
        return p2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user
