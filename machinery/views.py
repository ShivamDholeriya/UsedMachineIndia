from django.shortcuts import render

# Create your views here.

from django.shortcuts import render


def machinery_list(request):
    machinery_items = [
        {
            'name': 'Industrial CNC Machine',
            'category': 'Industrial Machinery',
            'price': '₹4,50,000',
            'location': 'Ahmedabad, Gujarat',
            'description': 'Used CNC machine in good working condition.',
            'image': 'images/CNC machine.png',
        },
        {
            'name': 'Hydraulic Press Machine',
            'category': 'Manufacturing Equipment',
            'price': '₹2,80,000',
            'location': 'Surat, Gujarat',
            'description': 'Industrial hydraulic press machine.',
            'image': 'images/hydraulic press.png',
        },
        {
            'name': 'Industrial Lathe Machine',
            'category': 'Industrial Machinery',
            'price': '₹1,75,000',
            'location': 'Vadodara, Gujarat',
            'description': 'Used lathe machine available for sale.',
            'image': 'images/lathe machine.png',
        },
    ]

    search_query = request.GET.get('search', '').strip()
    selected_category = request.GET.get('category', '').strip()

    if search_query:
        machinery_items = [
            item for item in machinery_items
            if search_query.lower() in item['name'].lower()
            or search_query.lower() in item['description'].lower()
        ]

    if selected_category:
        machinery_items = [
            item for item in machinery_items
            if item['category'] == selected_category
        ]

    categories = [
        'Industrial Machinery',
        'Manufacturing Equipment',
    ]

    context = {
        'machinery_items': machinery_items,
        'categories': categories,
        'search_query': search_query,
        'selected_category': selected_category,
    }

    return render(request, 'machinery/listings.html', context)
