from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.http import Http404
from .forms import EntryForm, TopicForm
from .models import Entry, Topic


def index(request):
    return render(request, 'MainApp/index.html')


@login_required
def topics(request):
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    context = {'all_topics': topics}
    return render(request, 'MainApp/topics.html', context)


@login_required
def topic(request, topic_id):
    t = get_object_or_404(Topic, id=topic_id, owner=request.user)
    entries = Entry.objects.filter(topic=t).order_by('-date_added')

    context = {'topic': t, 'entries': entries}
    return render(request, 'MainApp/topic.html', context)


@login_required
def new_topic(request):
    if request.method == 'POST':
        form = TopicForm(data=request.POST)

        if form.is_valid():
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()
            return redirect('MainApp:topics')
    else:
        form = TopicForm()

    context = {'form': form}
    return render(request, 'MainApp/new_topic.html', context)


@login_required
def new_entry(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id, owner=request.user)

    if topic.owner != request.user:
        raise Http404

    if request.method == 'POST':
        form = EntryForm(data=request.POST)

        if form.is_valid():
            entry = form.save(commit=False)
            entry.topic = topic
            entry.save()
            return redirect('MainApp:topic', topic_id=topic.id)
    else:
        form = EntryForm()

    context = {'topic': topic, 'form': form}
    return render(request, 'MainApp/new_entry.html', context)


@login_required
def edit_entry(request, entry_id):
    entry = get_object_or_404(Entry, id=entry_id, topic__owner=request.user)
    topic = entry.topic

    if topic.owner != request.user:
        raise Http404

    if request.method == 'POST':
        form = EntryForm(data=request.POST, instance=entry)

        if form.is_valid():
            form.save()
            return redirect('MainApp:topic', topic_id=topic.id)
    else:
        form = EntryForm(instance=entry)

    context = {'form': form, 'topic': topic, 'entry': entry}
    return render(request, 'MainApp/edit_entry.html', context)