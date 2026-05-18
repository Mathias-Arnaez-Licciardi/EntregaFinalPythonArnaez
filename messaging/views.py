from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import MessageForm
from .models import Message


@login_required
def inbox(request):
    received = Message.objects.filter(recipient=request.user).select_related('sender')
    return render(request, 'messaging/inbox.html', {'messages_received': received})


@login_required
def sent_messages(request):
    sent = Message.objects.filter(sender=request.user).select_related('recipient')
    return render(request, 'messaging/sent.html', {'messages_sent': sent})


@login_required
def message_detail(request, pk):
    message = get_object_or_404(Message, pk=pk)
    if message.recipient != request.user and message.sender != request.user:
        messages.error(request, 'No tenés permiso para ver ese mensaje.')
        return redirect('inbox')
    if message.recipient == request.user and not message.read:
        message.read = True
        message.save(update_fields=['read'])
    return render(request, 'messaging/detail.html', {'message_obj': message})


@login_required
def create_message(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.save()
            messages.success(request, 'Mensaje enviado correctamente.')
            return redirect('sent_messages')
    else:
        form = MessageForm()
    return render(request, 'messaging/form.html', {'form': form})
