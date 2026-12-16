from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from .models import HistoryEvent, Memory
from django.contrib.auth.decorators import login_required
from .forms import MemoryForm
# Create your views here.

def home(request):
    return render(request, 'home.html')


def timeline(request):
    events = HistoryEvent.objects.all().order_by('year')
    return render(request, 'timeline.html', {'events': events})


def memory(request):
    memories = Memory.objects.all()
    return render(request, 'memory_form.html', {'memories': memories})


def memory_detail(request, pk):
    selected_memory = get_object_or_404(Memory, pk=pk)
    return render(request, 'memory_detail.html', {'memory': selected_memory})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})
@login_required
def add_memory(request):
    if request.method == 'POST':
        form = MemoryForm(request.POST)

        if form.is_valid():
            memory = form.save(commit=False)
            memory.owner = request.user
            memory.contributor = request.user.username
            memory.save()

            return redirect('memory')
    else:
        form = MemoryForm()

    return render(request, 'add_memory.html', {'form': form})
    
@login_required
def edit_memory(request, pk):
    selected_memory = get_object_or_404(Memory, pk=pk, owner=request.user)

    if request.method == 'POST':
        form = MemoryForm(request.POST, instance=selected_memory)

        if form.is_valid():
            form.save()
            return redirect('memory_detail', pk=selected_memory.pk)

    else:
        form = MemoryForm(instance=selected_memory)

    return render(request, 'edit_memory.html', {
        'form': form,
        'memory': selected_memory
    })    

@login_required
def delete_memory(request, pk):
    selected_memory = get_object_or_404(Memory, pk=pk, owner=request.user)

    if request.method == 'POST':
        selected_memory.delete()
        return redirect('memory')

    return render(request, 'delete_memory.html', {
        'memory': selected_memory
    })    