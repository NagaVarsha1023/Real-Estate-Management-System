from django.shortcuts import render,redirect,get_object_or_404
from properties.models import allproperties,Visits
from properties.forms import propertiesForm,propertyForm
from accounts.models import Realtors
from bookings.models import AdvancePropertyBooking

# Create your views here.
def property_details(request,id):
    realtor = None
    property = allproperties.objects.get(id=id)
    realtor = Realtors.objects.filter(user=request.user).first()
    ptb = False
    ptr = False
    if property.property_type.lower() == 'buy':
        ptb = True
    if property.property_type.lower() == 'rental':
        ptr = True
    rooms = property.rallproperties.all()
    kitchens = property.kallproperties.all()
    bathrooms = property.baallproperties.all()
    balconies = property.ballproperties.all()
    livingareas = property.lallproperties.all()
    return render(request,'properties/property_detail.html',{
        'property': property,
        'rooms':rooms,
        'kitchens':kitchens,
        'bathrooms':bathrooms,
        'balconies':balconies,
        'livingareas':livingareas,
        'realtor':realtor,
        'ptb':ptb,
        'ptr':ptr,
    })


def add_property(request):
    if request.method == 'POST':
        # print("1")
        form = propertiesForm(request.POST, request.FILES)
        if form.is_valid():
            # print("2")
            property = form.save(commit=False)
            realtor = Realtors.objects.filter(user=request.user).first()
            property.realtor_name = realtor
            # property.verdict = "pending"
            property.save()
            # print("3")
            return redirect('dashboard') 
        else:
            # print("4")
            print(form.errors)
    else:
        print("5")
        form = propertiesForm()

    return render(request, 'properties/add_property.html', {'form': form})

def edit_property(request, id=0):
    property = get_object_or_404(allproperties, id=id)
    # Security check 
    if property.realtor_name.user.id != request.user.id:
        print('1')
        print(property.realtor_name.user, request.user)
        return redirect('dashboard')
    if request.method == 'POST':
        print('2')
        form = propertyForm(request.POST, request.FILES, instance=property)
        if form.is_valid():
            print('3')
            form.save()
            return redirect('dashboard')
    else:
        print('4')
        form = propertyForm(instance=property)
    return render(request, 'properties/edit_property.html', {'form': form})

def search(request,area=None):
    area = request.GET.get('area')
    properties = allproperties.objects.filter(area__icontains=area)
    return render(request, 'search.html', {'properties': properties , 'area':area})

def book_property(request,id):
    print("VIEW CALLED")
    property = allproperties.objects.get(id=id)
    emi_form= False
    adv_form = False
    emi=0
    commission = 0
    loan_amount = ''
    tenure_value = ''
    error =''
    adv_amount = property.price * 0.10
    realtor_charge = property.price * 0.015
    is_advance_booked = AdvancePropertyBooking.objects.filter(property=property).exists()
    if request.method == 'POST':
        print("POST RECEIVED")
        # If EMI button clicked
        if 'bemi' in request.POST:
            emi_form = True
        if 'emi_submit' in request.POST:
            emi_form = True
            loan_amount = request.POST['loan_amount']
            tenure_value = request.POST['tenure']
            # convert for calculation
            loan_amount_float = float(loan_amount)
            tenure = int(tenure_value)
            # 5% commission
            if loan_amount_float > property.price:
                error = "Loan amount is higher than property price. Loan can't be sanctioned."
            else:
                commission = property.price * 0.05
                # EMI calculation
                if tenure == 1:
                    annual_interest = 16
                elif tenure == 2:
                    annual_interest = 15
                elif tenure == 5:
                    annual_interest = 13
                elif tenure >= 10:
                    annual_interest = 11
                monthly_interest = annual_interest / (12 * 100)
                months = tenure * 12
                emi = ( loan_amount_float * monthly_interest * (1 + monthly_interest) ** months
                        ) / (
                        ((1 + monthly_interest) ** months) - 1
                        )
        if 'badv' in request.POST:
            print("Book Advance Clicked")   
            adv_form = True
    print("BOOKED STATUS FROM DB =", is_advance_booked)
    return render(request,'properties/book.html',{
        'property':property,
        'emi_form':emi_form,
        'emi': emi,
        'commission': commission,
        'loan_amount':loan_amount,
        'tenure_value':tenure_value,
        'error':error,
        'adv_form':adv_form,
        'adv_amount':adv_amount,
        'realtor_charge':realtor_charge,
        'is_advance_booked': is_advance_booked,
    })

def all(request):
    type = request.GET.get('type')
    if type == 'rental':
        properties = allproperties.objects.filter(
            property_type='RENTAL'
        )
    elif type == 'buy':
        properties = allproperties.objects.filter(
            property_type='BUY'
        )
    else:
        properties = allproperties.objects.all()
    return render(request, 'properties/all.html', {
        'properties': properties
    })

def visit(request, id):
    realtor = None
    property = allproperties.objects.get(id=id)
    realtor = Realtors.objects.filter(user=request.user).first()
    msg = ''
    show_facilities = False
    date = ''
    time = ''
    adv = property.price * 4
    if request.method == 'POST':
        # STEP 1
        if 'check' in request.POST:
            show_facilities = True
            date = request.POST['date']
            time = request.POST['time']

        # STEP 2
        elif 'book_visit' in request.POST:
            show_facilities = True
            date = request.POST['date']
            time = request.POST['time']
            Visits.objects.create(
                property=property,
                user=request.user,
                area=property.area,
                date=date,
                time=time
            )
            msg = "Visit booked successfully"

    return render(request, 'properties/visit.html', {
        'property': property,
        'msg': msg,
        'show_facilities': show_facilities,
        'date': date,
        'time': time,
        'adv':adv,
        'realtor':realtor,
    })






