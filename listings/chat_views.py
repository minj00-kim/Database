from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Listing, ChatRoom, ChatMessage
from .forms import ChatMessageForm


@login_required
def chat_list(request):
    rooms = ChatRoom.objects.filter(
        Q(seller=request.user) | Q(buyer=request.user)
    ).select_related('listing', 'buyer', 'seller')
    return render(request, 'listings/chat_list.html', {'rooms': rooms})


@login_required
def chat_room(request, room_id):
    room = get_object_or_404(ChatRoom, pk=room_id)
    if request.user not in [room.buyer, room.seller]:
        return redirect('listings:chat_list')

    messages_list = ChatMessage.objects.filter(room=room).order_by('created_at')

    if request.method == 'POST':
        form = ChatMessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.room = room
            message.save()

            status = request.POST.get('status')
            if status and request.user == room.seller:
                room.listing.status = status
                room.listing.save()

            return redirect('listings:chat_room', room_id=room_id)
    else:
        form = ChatMessageForm()

    return render(request, 'listings/chat_room.html', {
        'room': room,
        'listing': room.listing,
        'messages_list': messages_list,
        'form': form,
        'STATUS_CHOICES': Listing.STATUS_CHOICES,
    })


@login_required
def start_chat(request, listing_pk):
    listing = get_object_or_404(Listing, pk=listing_pk)
    if listing.seller == request.user:
        return redirect('listings:listing_detail', pk=listing_pk)

    room, created = ChatRoom.objects.get_or_create(
        listing=listing,
        buyer=request.user,
        defaults={'seller': listing.seller}
    )
    return redirect('listings:chat_room', room_id=room.pk)
