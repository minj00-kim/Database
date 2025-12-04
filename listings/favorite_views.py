from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Listing, Favorite


@login_required
def toggle_favorite(request, pk):
    listing = get_object_or_404(Listing, pk=pk)
    favorite, created = Favorite.objects.get_or_create(user=request.user, listing=listing)
    if not created:
        favorite.delete()
    return redirect('listings:listing_detail', pk=pk)


@login_required
def favorite_list(request):
    favorites = Favorite.objects.filter(user=request.user).select_related('listing')
    return render(request, 'listings/favorite_list.html', {'favorites': favorites})
