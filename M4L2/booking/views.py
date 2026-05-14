from django.shortcuts import render,redirect
from .models import Room, Booking
from .forms import BookingForm

def room_list(request):
    rooms = Room.objects.all()
    return render(request, 'booking/room_list.html',{'rooms':rooms})

def create_booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()
            return redirect('room_list')
    else:
        form = BookingForm()
    return render (request,"booking/booking_form.html",{"form":form}) 

