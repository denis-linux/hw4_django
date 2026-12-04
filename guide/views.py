from django.shortcuts import render, redirect
from django.views.decorators.http import require_GET, require_http_methods
from .models import Topic, Term
from .validation import validate


@require_GET
def home(request):
    return render(request, 'home.html', {'subject': 'Программирование на Python'})


@require_GET
def terms(request):
    return render(request, 'terms.html', {
        'items': Term.objects.select_related('topic').order_by('id'),
    })


@require_http_methods(['GET', 'POST'])
def topic_add(request):
    name = ''
    errors = []
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        if not 1 <= len(name) <= 80:
            errors.append('Название темы должно содержать от 1 до 80 символов.')
        else:
            Topic.objects.create(name=name)
            return redirect('terms')
    return render(request, 'topic_add.html', {'name': name, 'errors': errors})


@require_http_methods(['GET', 'POST'])
def add(request):
    term = definition = topic_id = ''
    errors = []
    if request.method == 'POST':
        term = request.POST.get('term', '').strip()
        definition = request.POST.get('definition', '').strip()
        topic_id = request.POST.get('topic_id', '').strip()
        errors = validate(term, definition)
        topic = None
        try:
            pk = int(topic_id)
            if 0 < pk <= 9223372036854775807:
                topic = Topic.objects.filter(pk=pk).first()
        except ValueError:
            pass
        if topic is None:
            errors.append('Выберите существующую тему.')
        if not errors:
            Term.objects.create(term=term, definition=definition, topic=topic)
            return redirect('terms')
    return render(request, 'add.html', {
        'term': term, 'definition': definition, 'topic_id': topic_id,
        'errors': errors, 'topics': Topic.objects.all().order_by('id'),
    })


@require_GET
def stats(request):
    topics = Topic.objects.all().order_by('id')
    rows = [{'name': topic.name, 'count': Term.objects.filter(topic=topic).count()} for topic in topics]
    return render(request, 'stats.html', {
        'topic_count': Topic.objects.count(),
        'term_count': Term.objects.count(),
        'rows': rows,
    })
