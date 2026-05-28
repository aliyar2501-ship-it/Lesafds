from django import forms


class FeedbackForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        label="Ваше имя",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Иван Иванов'})
    )
    email = forms.EmailField(
        label="Электронная почта",
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.com'})
    )
    subject = forms.CharField(
        max_length=200,
        label="Тема обращения",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    message = forms.CharField(
        label="Текст сообщения",
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Введите ваше сообщение...'})
    )

    # Расширенный инструмент: кастомная валидация поля email
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and email.endswith('.xyz'):
            raise forms.ValidationError("Регистрация с доменов .xyz запрещена из-за спама!")
        return email