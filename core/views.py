from django.shortcuts import render
from django.contrib import messages
from .forms import FeedbackForm


def feedback_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            # Получаем очищенные данные из формы
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']

            # Здесь могла бы быть логика отправки письма: send_mail(subject, message, email, ['admin@site.kz'])

            # Выводим сообщение об успешной обработке данных
            messages.success(request, f'Спасибо, {name}! Ваше обращение принято.')

            # Создаем чистую форму для отображения после отправки
            form = FeedbackForm()
    else:
        form = FeedbackForm()

    return render(request, 'core/feedback.html', {'form': form})