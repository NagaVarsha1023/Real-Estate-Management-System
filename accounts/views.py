from django.shortcuts import render,redirect
from accounts.forms import UserForm,UserProfileForm,UserUpdateForm,UserUpdateProfileForm,RealtorForm,RealtorProfileForm,Enquiry_Form,RealtorUpdateForm
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from properties.models import allproperties,Visits
from accounts.models import Realtors
from accounts.models import UserData
from django.core.paginator import Paginator
from bookings.models import Bookings,AdvancePropertyBooking

# Create your views here.
def registration(request): 
    registered=False
    if request.method=="POST":
        form1=UserForm(request.POST)
        form2=UserProfileForm(request.POST,request.FILES)
        if form1.is_valid() and form2.is_valid():
            user=form1.save()
            user.set_password(user.password)
            user.save()
            profile=form2.save(commit=False)
            profile.user=user
            profile.save()
            registered = True
            
            # data=form1.cleaned_data
            # uname=data['username']
            # uemail=data['email']
            # print(uname)
            # print(uemail)
    else: 
        form1=UserForm()
        form2=UserProfileForm()
    return render(request,"registration.html",{'form1':form1,'form2':form2,'registered':registered})

def user_login(request):
    if request.method=='POST':
        Username=request.POST['username']
        password=request.POST['password']
        # to print in cmd
        # print(username)
        # print(password)
        user=authenticate(username=Username,password=password)
        #//--------------form.username=login.username-----------//
        
        if user:
            if user.is_active:
                login(request,user)
                realtor=Realtors.objects.filter(user=user).first()
                if realtor:
                    if realtor.is_approved:
                        return redirect('dashboard')
                    else:
                        return HttpResponse("you need to wait for admin's approval..it is still pending")
                else:
                    return redirect('home')
            else:
                return HttpResponse("User is not active")
        else:
            return HttpResponse("Please check your Credentials")
    return render(request,"login.html")


@login_required(login_url="login")
def home(request):
    details=allproperties.objects.all()
    realtor_property=Realtors.objects.all()
    print(details)
    return render(request,'home.html',{'details':details,'realtor_property':realtor_property})

@login_required(login_url="login")
def user_logout(request):
    logout(request)
    return redirect("login")

@login_required(login_url="login")
def user_profile(request):
    user = request.user
    realtor = Realtors.objects.filter(
        user=user
    ).first()
    userdata = UserData.objects.filter(
        user=user
    ).first()
    visits = Visits.objects.filter(
        user=user
    )
    bookings = Bookings.objects.filter(user=user)
    booked = AdvancePropertyBooking.objects.filter(property__realtor_name__user=request.user)
    return render(request, "profile.html", {
        'realtor': realtor,
        'userdata': userdata,
        'visits': visits,
        'bookings':bookings,
        'booked':booked,
    })

@login_required(login_url="login")
def update(request):
    if request.method == 'POST':
        form = UserUpdateForm(
            request.POST,
            instance=request.user
        )
        if hasattr(request.user, 'userdata'):
            form2 = UserUpdateProfileForm(
                request.POST,
                request.FILES,
                instance=request.user.userdata
            )
        elif hasattr(request.user, 'realtors'):
            form2 = RealtorUpdateForm(
                request.POST,
                request.FILES,
                instance=request.user.realtors
            )
        if form.is_valid() and form2.is_valid():
            form.save()
            form2.save()
            return redirect('profile')
    else:
        form = UserUpdateForm(
            instance=request.user
        )
        if hasattr(request.user, 'userdata'):
            form2 = UserUpdateProfileForm(
                instance=request.user.userdata
            )
        elif hasattr(request.user, 'realtors'):
            form2 = RealtorUpdateForm(
                instance=request.user.realtors
            )
    return render(request,"update.html",{
            'form': form,
            'form2': form2
        }
    )

def realtorregister(request): 
    registered=False
    if request.method=="POST":
        form4=RealtorForm(request.POST)
        form5=RealtorProfileForm(request.POST,request.FILES)
        if form4.is_valid() and form5.is_valid():
            user=form4.save()
            user.set_password(user.password)
            user.save()
            profile=form5.save(commit=False)
            profile.user=user
            profile.save()
            registered = True
    else: 
        form4=RealtorForm()
        form5=RealtorProfileForm()#to display from details
    return render(request,"realtorreg.html",{'form4':form4,'form5':form5,'registered':registered})

@login_required(login_url="login")
def dashboard(request):
    user = request.user
    realtor = Realtors.objects.filter(user=user).first()
    if realtor:
        properties = allproperties.objects.filter(realtor_name=realtor)
        paginator = Paginator(properties,1)
        page = request.GET.get('pg')
        properties = paginator.get_page(page)
    else:
        properties = []
    return render(request, 'dashboard.html', {
        'properties': properties,
        'realtor': realtor
    })

@login_required(login_url="login")
def realtor_detail(request):
    return render(request, "realtors/realtordetail.html")

def enquiry_form(request):
    s=False
    if request.method == 'POST':
        form = Enquiry_Form(request.POST)
        if form.is_valid():
            form.save()
            s=True
            # form = Enquiry_Form()
    else:
        form = Enquiry_Form()
    return render(request,'enquiry.html',{'form':form,'s':s})