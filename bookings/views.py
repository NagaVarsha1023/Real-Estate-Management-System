from django.shortcuts import render,redirect
from bookings.models import Bookings
from properties.models import allproperties,Visits
from bookings.models import AdvancePropertyBooking
from accounts.models import UserData

# Create your views here.
def bookhouse(request,id):
    # realtor = None
    property = allproperties.objects.get(id=id)
    # realtor = Realtors.objects.filter(user=request.user).first()
    adv= property.price * 4
    tadv=''
    msg=''
    if request.method == 'POST':
        tadv = float(request.POST['tadv'])
        min_token = adv * 0.10
        # check token advance
        if tadv < min_token:
            msg = "Token Advance is less than 10% of main advance"
        else:
            booking = Bookings.objects.create(
                property=property,
                user=request.user,
                owner_name=property.owner_name,
                area=property.area,
                rent=property.price,
                advance_amount=adv,
                token_advance=tadv,
                is_booked=True
            )
            msg = "Booking Successful"

            Visits.objects.filter(
                property=property,
                user=request.user
            ).update(is_booked=True)

            return redirect('booksuccess',booking.id)
    return render(request,'properties/book_house.html',{
        # 'realtor':realtor,
        'property':property,
        'adv':adv,
        'tadv':tadv,
        'msg':msg,

    })

def book_success(request,id):
    # property = allproperties.objects.get(id=id)
    booking = Bookings.objects.get(id=id)
    return render(request,'properties/booksuccess.html',{
            'Bookings': booking,
            # 'property':property,
    })


def book_adv(request, id):

    property = allproperties.objects.get(id=id)

    realtor_charge = property.price * 0.05
    adv_amount = property.price * 0.20
    is_advance_booked = AdvancePropertyBooking.objects.filter(property=property).exists()


    if request.method == 'POST':

        print("POST RECEIVED")
        print(request.POST)

        if 'bp' in request.POST:

            print("BOOK PROPERTY CLICKED")

            AdvancePropertyBooking.objects.create(
                user=request.user,
                property=property,
                owner_name=property.owner_name,
                property_type=property.property_type,
                area=property.area,
                property_age=property.age,
                property_price=property.price,
                realtor_charge=realtor_charge,
                advance_amount=adv_amount
            )
            print("SAVED SUCCESSFULLY")
            print("BOOKED STATUS =",is_advance_booked)

            return redirect('home')   # or profile/booksuccess

    return render(request, 'properties/book.html', {
        'property': property,
        'realtor_charge': realtor_charge,
        'adv_amount': adv_amount,
        'adv_form': True,
        'is_advance_booked': is_advance_booked,
    })

# def agreement(request, id):

#     booking = AdvancePropertyBooking.objects.get(id=id)

#     buyer = booking.user
#     buyer_data = UserData.objects.filter(user=buyer).first()

#     realtor = booking.property.realtor_name
#     owner_user = realtor.user

#     agreement_created = False
#     stamp_price = ''
#     remaining_amount = booking.property_price - booking.advance_amount

#     if request.method == 'POST':
#         stamp_price = request.POST.get('stamp_price')
#         agreement_created = True

#     return render(request, 'agreement.html', {

#         'agreement_created': agreement_created,
#         'stamp_price': stamp_price,

#         # First Party (Owner)
#         'owner_name': booking.owner_name,
#         'owner_phone': realtor.phone,
#         'owner_email': owner_user.email,
#         'owner_address': realtor.address,

#         # Second Party (Buyer)
#         'buyer_name': buyer.username,
#         'buyer_phone': buyer_data.phone if buyer_data else '',
#         'buyer_email': buyer.email,
#         'buyer_address': (
#             f"{buyer_data.house_no}, "
#             f"{buyer_data.street}, "
#             f"{buyer_data.landmark}, "
#             f"{buyer_data.city}, "
#             f"{buyer_data.state}, "
#             f"{buyer_data.zipcode}"
#         ) if buyer_data else '',

#         # Property Details
#         'property_price': booking.property_price,
#         'advance_paid': booking.advance_amount,
#         'remaining_amount':remaining_amount,
#     })

def agreement(request, id):

    booking = AdvancePropertyBooking.objects.get(id=id)

    if request.method == 'POST':

        owner_phone = request.POST.get('owner_phone')
        owner_email = request.POST.get('owner_email')
        owner_address = request.POST.get('owner_address')

        buyer_name = request.POST.get('buyer_name')
        buyer_phone = request.POST.get('buyer_phone')
        buyer_email = request.POST.get('buyer_email')
        buyer_address = request.POST.get('buyer_address')

        property_price = int(request.POST.get('property_price'))
        advance_paid = int(request.POST.get('advance_paid'))

        stamp_price = request.POST.get('stamp_price')

        remaining_amount = property_price - advance_paid

        return render(request, 'agreement.html', {

            'agreement_created': True,

            'owner_name': booking.owner_name,
            'owner_phone': owner_phone,
            'owner_email': owner_email,
            'owner_address': owner_address,

            'buyer_name': buyer_name,
            'buyer_phone': buyer_phone,
            'buyer_email': buyer_email,
            'buyer_address': buyer_address,

            'property_price': property_price,
            'advance_paid': advance_paid,
            'stamp_price': stamp_price,
            'remaining_amount': remaining_amount,
        })

    return render(request, 'agreement.html', {

        'agreement_created': False,
        'owner_name': booking.owner_name,

    })