from django.shortcuts import render


def seller_dashboard(request):
    return render(request, 'seller_profiles/dashboard.html')