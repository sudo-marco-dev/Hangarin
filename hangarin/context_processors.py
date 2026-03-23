from hangarin.models import Category, Priority


def sidebar_context(request):
    """Inject categories and priorities into every template context."""
    return {
        'all_categories': Category.objects.all().order_by('name'),
        'all_priorities': Priority.objects.all().order_by('name'),
    }
