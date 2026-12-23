from django.shortcuts import render
from .forms import MediaTestForm


def home(request):
    return render(request, 'core/home.html')

def media_test(request):
    uploaded_image = None

    if request.method == 'POST':
        form = MediaTestForm(request.POST, request.FILES)

        if form.is_valid():
            uploaded_image = form.cleaned_data['image']

            import os
            from django.conf import settings

            upload_path = os.path.join(
                settings.MEDIA_ROOT,
                uploaded_image.name
            )

            os.makedirs(settings.MEDIA_ROOT, exist_ok=True)

            with open(upload_path, 'wb+') as destination:
                for chunk in uploaded_image.chunks():
                    destination.write(chunk)
    else:
        form = MediaTestForm()

    return render(request, 'core/media_test.html', {
        'form': form,
        'uploaded_image': uploaded_image,
    })