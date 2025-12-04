from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.conf import settings
from .models import Listing, Favorite, Report
from .forms import ListingForm


def listing_list(request):
    listings = Listing.objects.all().order_by('-created_at')

    category = request.GET.get('category')
    status = request.GET.get('status')
    query = request.GET.get('query')

    if category:
        listings = listings.filter(category=category)
    if status:
        listings = listings.filter(status=status)
    if query:
        listings = listings.filter(title__icontains=query)

    return render(request, 'listings/listing_list.html', {
        'listings': listings,
        'selected_category': category,
        'selected_status': status,
        'search_query': query,
    })


def listing_create(request):
    if request.method == "POST":
        form = ListingForm(request.POST, request.FILES)
        if form.is_valid():
            listing = form.save(commit=False)
            if request.user.is_authenticated:
                listing.seller = request.user
            listing.save()
            return redirect("listings:listing_detail", pk=listing.pk)
    else:
        form = ListingForm()

    return render(
        request,
        "listings/listing_form.html",
        {
            "form": form,
            "KAKAO_JS_KEY": settings.KAKAO_JS_KEY,  # 폼에서도 지도 써야 하니까
        },
    )


def listing_detail(request, pk):
    listing = get_object_or_404(Listing, pk=pk)
    return render(
        request,
        "listings/listing_detail.html",
        {
            "listing": listing,
            "KAKAO_JS_KEY": settings.KAKAO_JS_KEY,  # 상세 페이지 지도에서도 사용
        },
    )

@login_required
def listing_update(request, pk):
    """물품 수정"""
    listing = get_object_or_404(Listing, pk=pk, seller=request.user)
    if request.method == 'POST':
        form = ListingForm(request.POST, request.FILES, instance=listing)
        if form.is_valid():
            form.save()
            return redirect('listings:listing_detail', pk=pk)
    else:
        form = ListingForm(instance=listing)
    return render(request, 'listings/listing_form.html', {'form': form})


@login_required
def listing_delete(request, pk):
    listing = get_object_or_404(Listing, pk=pk, seller=request.user)
    if request.method == 'POST':
        listing.delete()
        return redirect('listings:listing_list')
    return render(request, 'listings/listing_confirm_delete.html', {'listing': listing})


@login_required
def my_store(request, pk):
    seller_user = get_object_or_404(User, pk=pk)
    listings = Listing.objects.filter(seller=seller_user)
    return render(request, 'listings/my_store.html', {
        'seller_user': seller_user,
        'listings': listings
    })


def listing_create(request):
    if request.method == "POST":
        form = ListingForm(request.POST, request.FILES)
        if form.is_valid():
            listing = form.save(commit=False)
            # 필요하면 request.user도 연결
            listing.seller = request.user
            listing.save()
            return redirect("listings:listing_detail", pk=listing.pk)
    else:
        form = ListingForm()

    return render(request, "listings/listing_form.html", {
        "form": form,
        "KAKAO_JS_KEY": settings.KAKAO_JS_KEY,
    })