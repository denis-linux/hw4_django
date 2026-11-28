from django.shortcuts import render, redirect
from django.views.decorators.http import require_GET, require_http_methods
from .storage import read_terms, add_term


@require_GET
def home(request):
    return render(request, 'home.html', {'subject': 'Программирование на Python'})


@require_GET
def terms(request):
    q = request.GET.get('q', '').strip()
    items = [item for item in read_terms() if q.casefold() in item['term'].casefold()]
    return render(request, 'terms.html', {'items': items, 'q': q})


def validate(term, definition):
    errors = []
    if not 1 <= len(term) <= 100:
        errors.append('Термин должен содержать от 1 до 100 символов.')
    if not 1 <= len(definition) <= 1000:
        errors.append('Определение должно содержать от 1 до 1000 символов.')
    return errors


@require_http_methods(['GET', 'POST'])
def add(request):
    term = definition = ''
    errors = []
    if request.method == 'POST':
        term = request.POST.get('term', '')
        definition = request.POST.get('definition', '')
        errors = validate(term.strip(), definition.strip())
        if not errors:
            add_term(term.strip(), definition.strip())
            return redirect('terms')
    return render(request, 'add.html', {'term': term, 'definition': definition, 'errors': errors})


@require_GET
def stats(request):
    items = read_terms()
    count = len(items)
    average = round(sum(len(item['definition'].split()) for item in items) / count, 1) if count else 0
    return render(request, 'stats.html', {'count': count, 'average': average})
