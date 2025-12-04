from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.contrib.auth.models import User

from .models import Listing, Report
from .forms import ReportForm


@login_required
def report_user(request, user_pk):
    reported_user = get_object_or_404(User, pk=user_pk)
    if request.method == 'POST':
        form = ReportForm(request.POST)
        if form.is_valid():
            report = form.save(commit=False)
            report.reporter = request.user
            report.reported_user = reported_user
            report.save()
            messages.success(request, "유저 신고가 접수되었습니다.")
            return redirect('listings:listing_list')
    else:
        form = ReportForm()
    return render(request, 'listings/report_form.html', {'form': form})


@login_required
def report_listing(request, listing_pk):
    listing = get_object_or_404(Listing, pk=listing_pk)
    if request.method == 'POST':
        form = ReportForm(request.POST)
        if form.is_valid():
            report = form.save(commit=False)
            report.reporter = request.user
            report.reported_listing = listing
            report.save()
            messages.success(request, "신고가 접수되었습니다.")
            return redirect('listings:listing_list')
    else:
        form = ReportForm()
    return render(request, 'listings/report_form.html', {'form': form })


@staff_member_required
def reported_listings(request):
    reports = Report.objects.filter(reported_listing__isnull=False).select_related('reported_listing')
    listings = set(report.reported_listing for report in reports)

    return render(request, 'listings/reported_listings.html', {
        'listings': listings
    })
