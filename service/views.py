from django.shortcuts import render, redirect
from django.db import connection
import os
from django.conf import settings
from django.utils import timezone
from .models import Users
from django.contrib import messages
from django.http import HttpResponse
from datetime import datetime
from .models import Reply
from .models import UserPhotos
from .models import Payment
from django.shortcuts import render, get_object_or_404
from .models import UserProfile
from .models import Viewfullprofile
from django.views.decorators.csrf import csrf_exempt
from .models import Viewfullprofile
from .models import SuccessStories
from .models import WhyPerfectjodi
from .models import ChatPlan
from .models import PremiumMember
from .models import Steps
from .models import FooterSocialLink
from .models import FooterQuickLink
from .models import FooterService
from .models import ContactInfo
from .models import SuccessStoryAdmin
from .models import ProfileViewModel
from .models import BoyProfile
from .models import GirlProfile,Feedback
from django.contrib.auth.hashers import check_password,make_password
from .models import (
    PersonalDetails,
    HoroscopeDetails,
    EducationProfessionalDetails,
    AddressDetails,
    FamilyBackground,
    Expectations,
    ProfilePhotos
)
from .models import HomePageContent
from django.db import IntegrityError
from .models import  Interest
import base64
from django.http import JsonResponse

#def masterPage(request):
 #   return render(request,"index.html")

def about(request):
    return render(request,"about.html")




def girlprofile(request):
    return render(request,"girlprofile.html")

def boyprofile(request):
    return render(request,"boyprofile.html")

def home(request):
    return render(request,"home.html")

def payment(request):
    return render(request,"payment.html")

def paysuccess(request):
    return render(request,"paysuccess.html")

def plan(request):
    return render(request,"plan.html")

def profile(request):
    return render(request,"profile.html")

def profiledetail(request):
    return render(request,"profiledetail.html")



def thankyou(request):
    return render(request,"thankyou.html")

def uploadphotos(request):
    return render(request,"uploadphotos.html")

def userlogin(request):
    return render(request,"userlogin.html")


def viewedme(request):
    if 'usergender' not in request.session:
        messages.error(request, "Please login first.")
        return redirect('userlogin')

    user_gender = request.session['usergender'].lower()  # normalize to 'male' or 'female'

    # Updated male profiles (3 boys)
    male_profiles = [
        {'id':9 , 'name': 'Harsh Yadav', 'age': 25, 'city': 'Unknown', 'img': 'Images/boy1.jpg'},
        {'id':10 ,'name': 'Rohan Rajput', 'age': 28, 'city': 'Unknown', 'img': 'Images/boy2.jpg'},
        {'id':11 ,'name': 'Rushikesh Jadhav', 'age': 26, 'city': 'Unknown', 'img': 'Images/boy3.jpg'},
    ]

    # Updated female profiles (3 girls)
    female_profiles = [
        {'id':1 ,'name': 'Yashika Sharma', 'age': 28, 'city': 'Unknown', 'img': 'Images/girl1.jpg'},
        {'id':2 ,'name': 'Rashmi Jadhav', 'age': 26, 'city': 'Unknown', 'img': 'Images/girl2.jpg'},
        {'id':3 ,'name': 'Nidhi Panari', 'age': 25, 'city': 'Unknown', 'img': 'Images/girl3.jpg'},
    ]

    # Show opposite gender profiles
    profiles_to_show = female_profiles if user_gender == 'male' else male_profiles

    return render(request, 'viewedme.html', {'profiles': profiles_to_show})


def viewfullprofile(request):
    return render(request,"viewfullprofile.html")



def editprofile(request):
    user_email = request.session.get('user_id')  # or request.user.email if using auth
    try:
        personal = PersonalDetails.objects.get(id=user_email)  # fetch personal details
        horoscope = HoroscopeDetails.objects.filter(user=personal).first()
        education = EducationProfessionalDetails.objects.filter(user=personal).first()
        address = AddressDetails.objects.filter(user=personal).first()
        family = FamilyBackground.objects.filter(user=personal).first()
        expectation = Expectations.objects.filter(user=personal).first()
        photos = ProfilePhotos.objects.filter(user=personal).first()
    except PersonalDetails.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect('home')

    if request.method == "POST":
        # Update Personal Details
        personal.profile_for = request.POST.get('profile_for')
        personal.gender = request.POST.get('gender')
        personal.marital_status = request.POST.get('marital_status')
        personal.religion = request.POST.get('religion')
        personal.caste = request.POST.get('caste')
        personal.sub_caste = request.POST.get('sub_caste')
        personal.mother_tongue = request.POST.get('mother_tongue')
        personal.first_name = request.POST.get('first_name')
        personal.middle_name = request.POST.get('middle_name')
        personal.last_name = request.POST.get('last_name')
        personal.dob = request.POST.get('dob')
        personal.height_feet = request.POST.get('height_feet')
        personal.height_inches = request.POST.get('height_inches')
        personal.weight = request.POST.get('weight')
        personal.blood_group = request.POST.get('blood_group')
        personal.complexion = request.POST.get('complexion')
        personal.disability = request.POST.get('disability')
        personal.disability_detail = request.POST.get('disability_detail')
        personal.diet = request.POST.get('diet')
        personal.spectacles = request.POST.get('spectacles')
        personal.lens = request.POST.get('lens')
        personal.personality = request.POST.get('personality')
        personal.save()

        # Update Horoscope Details
        if horoscope:
            horoscope.birth_time = request.POST.get('birth_time')
            horoscope.birth_place = request.POST.get('birth_place')
            horoscope.rashi = request.POST.get('rashi')
            horoscope.manglik = request.POST.get('manglik')
            horoscope.save()

        # Update Education / Professional Details
        if education:
            education.education_area = request.POST.get('education_area')
            education.education_details = request.POST.get('education_details')
            education.occupation_type = request.POST.get('occupation_type')
            education.occupation_details = request.POST.get('occupation_details')
            education.income = request.POST.get('income')
            education.working_location = request.POST.get('working_location')
            education.save()

        # Update Address
        if address:
            address.id_proof_number = request.POST.get('id')
            address.state = request.POST.get('state')
            address.district = request.POST.get('district')
            address.taluka = request.POST.get('taluka')
            address.city = request.POST.get('city')
            address.mobile_no = request.POST.get('mobile')
            address.full_address = request.POST.get('full_address')
            address.save()

        # Update Family
        if family:
            family.father_name = request.POST.get('father_name')
            family.mother_name = request.POST.get('mother_name')
            family.father_occupation = request.POST.get('father_occupation')
            family.mother_occupation = request.POST.get('mother_occupation')
            family.brothers = request.POST.get('brothers')
            family.sisters = request.POST.get('sisters')
            family.save()

        # Update Expectations
        if expectation:
            expectation.exp_qualification = request.POST.get('exp_qualification')
            expectation.exp_profession = request.POST.get('exp_profession')
            expectation.exp_caste = request.POST.get('exp_caste')
            expectation.exp_marital_status = request.POST.get('exp_marital_status')
            expectation.other_expectations = request.POST.get('other_expectations')
            expectation.save()

        # Update Photos (if any)
        if photos:
            if 'main_photo' in request.FILES:
                photos.main_photo = request.FILES['main_photo']
            if 'photo1' in request.FILES:
                photos.photo1 = request.FILES['photo1']
            if 'photo2' in request.FILES:
                photos.photo2 = request.FILES['photo2']
            if 'photo3' in request.FILES:
                photos.photo3 = request.FILES['photo3']
            photos.save()

        messages.success(request, "Profile updated successfully!")
        return redirect('editprofile')

    # Dropdown options
    profile_for_options = ["Self", "Son", "Daughter", "Brother", "Sister", "Relative", "Friend"]
    gender_options = ["Male", "Female", "Other"]
    marital_status_options = ["Never Married", "Divorced", "Widower", "Separated"]
    religion_options = ["Hindu", "Muslim", "Christian", "Sikh", "Other"]
    caste_options = ["Brahmin", "Kshatriya", "Vaishya", "Shudra", "Other"]
    mother_tongue_options = ["Hindi", "Marathi", "English", "Gujarati", "Other"]
    education_options = ["High School", "Bachelors", "Masters", "PhD", "Other"]
    occupation_options = ["Student", "Engineer", "Doctor", "Business", "Other"]
    country_options = ["India", "USA", "UK", "Canada", "Other"]

    context = {
        "personal": personal,
        "horoscope": horoscope,
        "education": education,
        "address": address,
        "family": family,
        "expectation": expectation,
        "photos": photos,
        "profile_for_options": profile_for_options,
        "gender_options": gender_options,
        "marital_status_options": marital_status_options,
        "religion_options": religion_options,
        "caste_options": caste_options,
        "mother_tongue_options": mother_tongue_options,
        "education_options": education_options,
        "occupation_options": occupation_options,
        "country_options": country_options,
    }
    return render(request, "editprofile.html", context)

def is_blocked(user1, user2):
    """Check if either user has blocked the other"""
    return ReportBlock.objects.filter(
        action_type=ReportBlock.BLOCK,
        reporter=user1,
        reported_user=user2
    ).exists() or ReportBlock.objects.filter(
        action_type=ReportBlock.BLOCK,
        reporter=user2,
        reported_user=user1
    ).exists()


def bprofiledetail(request, id=9):
    # Logged-in user (jo session me hai)
    logged_in_id = request.session.get("user_id")
    if not logged_in_id:
        return redirect("login")  # agar login nahi hai

    logged_in_user = get_object_or_404(PersonalDetails, id=logged_in_id)
    person = get_object_or_404(PersonalDetails, id=id)

    # 🔹 Block check
    if is_blocked(logged_in_user, person):
        return render(request, "blocked.html", {
            "message": "🚫 You cannot view this profile because one of you has blocked the other."
        })
    
    # 🔹 Suspended check
    if person.is_suspended:
       return render(request, "suspended.html", {
        "message": "🚫 This user has been suspended and their profile is not available."
    })


    # Related Data
    horoscope = HoroscopeDetails.objects.filter(user_id=id).first()
    education = EducationProfessionalDetails.objects.filter(user_id=id).first()
    address = AddressDetails.objects.filter(user_id=id).first()
    family = FamilyBackground.objects.filter(user_id=id).first()
    expectations = Expectations.objects.filter(user_id=id).first()
    photos = ProfilePhotos.objects.filter(user=person).first()

    # Age calculation
    age = None
    if person.dob:
        today = date.today()
        age = today.year - person.dob.year - (
            (today.month, today.day) < (person.dob.month, person.dob.day)
        )

    context = {
        "personal": person,
        "horoscope": horoscope,
        "education": education,
        "address": address,
        "family": family,
        "expectations": expectations,
        "photos": photos,
        "age": age,
    }
    return render(request, "bprofiledetail.html", context)


def gprofiledetail(request, id=1):
    # Logged-in user
    logged_in_id = request.session.get("user_id")
    if not logged_in_id:
        return redirect("login")

    logged_in_user = get_object_or_404(PersonalDetails, id=logged_in_id)
    person = get_object_or_404(PersonalDetails, id=id)

    # 🔹 Block check
    if is_blocked(logged_in_user, person):
        return render(request, "blocked.html", {
            "message": "🚫 You cannot view this profile because one of you has blocked the other."
        })
    
    # 🔹 Suspended check
    if person.is_suspended:
      return render(request, "suspended.html", {
        "message": "🚫 This user has been suspended and their profile is not available."
    })


    # Related Data
    horoscope = HoroscopeDetails.objects.filter(user_id=id).first()
    education = EducationProfessionalDetails.objects.filter(user_id=id).first()
    address = AddressDetails.objects.filter(user_id=id).first()
    family = FamilyBackground.objects.filter(user_id=id).first()
    expectations = Expectations.objects.filter(user_id=id).first()
    photos = ProfilePhotos.objects.filter(user_id=id).first()

    # Age calculation
    age = None
    if person.dob:
        today = date.today()
        age = today.year - person.dob.year - (
            (today.month, today.day) < (person.dob.month, person.dob.day)
        )

    context = {
        "personal": person,
        "horoscope": horoscope,
        "education": education,
        "address": address,
        "family": family,
        "expectations": expectations,
        "photos": photos,
        "age": age,
    }
    return render(request, "gprofiledetail.html", context)


def inbox(request):
    user_id = request.session.get("user_id")
    user = get_object_or_404(PersonalDetails, id=user_id)

    messages_list = Reply.objects.filter(
        receiver_name=f"{user.first_name} {user.last_name}"
    ).order_by('-sent_at')

    for msg in messages_list:
        # Handle None sender_name safely
        if msg.sender_name:
            first_name_part = msg.sender_name.split()[0]
            sender = PersonalDetails.objects.filter(first_name=first_name_part).first()
        else:
            sender = None

        if sender:
            photos = ProfilePhotos.objects.filter(user=sender).first()
            if photos and photos.main_photo:
                # Binary → Base64 string
                msg.sender_photo = base64.b64encode(photos.main_photo).decode("utf-8")
            else:
                msg.sender_photo = None
        else:
            msg.sender_photo = None

    return render(request, "inbox.html", {"messages": messages_list})

def mymatches(request):
    return render(request,"mymatches.html")

def profiledetail(request):
    return render(request,"profiledetail.html")

def successstories(request):
    return render(request,"successstories.html")


def register(request):
    return render(request, 'userlogin.html')

def basic_payment(request):
    return render(request, 'basic_payment.html')  # for Rs.599 basic plan

def premium_payment(request):
    return render(request, 'premium_payment.html')


# ✅ Registration View – full working version



def login_view(request):
    # GET ya POST se next le lo
    next_url = request.GET.get('next') or request.POST.get('next')
    
    # Agar next_url string 'None' hai, treat it as None
    if next_url == 'None':
        next_url = None

    if request.method == 'POST':
        email = request.POST.get('email').strip().lower()
        password = request.POST.get('password')

        try:
            user = PersonalDetails.objects.get(email=email)

            if password == user.password:
                request.session['user_id'] = user.id
                request.session['user_name'] = user.first_name
                request.session['usergender'] = user.gender

                # ✅ redirect to next if valid
                return redirect(next_url) if next_url else redirect('home')
            else:
                messages.error(request, "Incorrect password.")
        except PersonalDetails.DoesNotExist:
            messages.error(request, "Email not found.")

    # GET request
    return render(request, 'userlogin.html', {'next': next_url})


def register_view(request):
    if request.method == 'POST':
        # Save Personal Details
        personal = PersonalDetails(
            profile_for=request.POST.get('profile_for'),
            first_name=request.POST.get('first_name'),
            middle_name=request.POST.get('middle_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            password=request.POST.get('password'),  # NOTE: Hash password in real apps!
            dob=request.POST.get('dob'),
            caste=request.POST.get('caste'),
            sub_caste=request.POST.get('sub_caste'),
            marital_status=request.POST.get('marital_status'),
            height_feet=request.POST.get('height_feet'),
            height_inches=request.POST.get('height_inches'),
            weight=request.POST.get('weight'),
            blood_group=request.POST.get('blood_group'),
            complexion=request.POST.get('complexion'),
            disability=request.POST.get('disability'),
            disability_detail=request.POST.get('disability_detail'),
            diet=request.POST.get('diet'),
            spectacles=request.POST.get('spectacles'),
            lens=request.POST.get('lens'),
            personality=request.POST.get('personality'),
             gender=request.POST.get('gender'),
            created_at=timezone.now()
        )
        personal.save()

        # Save Horoscope Details
        horoscope = HoroscopeDetails(
            birth_time=request.POST.get('birth_time'),
            birth_place=request.POST.get('birth_place'),
            rashi=request.POST.get('rashi'),
            manglik=request.POST.get('manglik'),
            created_at=timezone.now()
        )
        horoscope.save()

        # Save Education / Professional Details
        education = EducationProfessionalDetails(
            education_area=request.POST.get('education_area'),
            education_details=request.POST.get('education_details'),
            occupation_type=request.POST.get('occupation_type'),
            occupation_details=request.POST.get('occupation_details'),
            income=request.POST.get('income'),
            working_location=request.POST.get('working_location'),
            created_at=timezone.now()
        )
        education.save()

        # Save Address Details
        address = AddressDetails(
            id_proof_number=request.POST.get('id'),
            state=request.POST.get('state'),
            district=request.POST.get('district'),
            taluka=request.POST.get('taluka'),
            city=request.POST.get('city'),
            mobile_no=request.POST.get('mobile'),
            email=request.POST.get('email'),
            full_address=request.POST.get('full_address')
        )
        address.save()

        # Save Family Background
        family = FamilyBackground(
            father_name=request.POST.get('father_name'),
            mother_name=request.POST.get('mother_name'),
            father_occupation=request.POST.get('father_occupation'),
            mother_occupation=request.POST.get('mother_occupation'),
            brothers=request.POST.get('brothers'),
            sisters=request.POST.get('sisters')
        )
        family.save()

        # Save Expectations
        expectation = Expectations(
            exp_qualification=request.POST.get('exp_qualification'),
            exp_profession=request.POST.get('exp_profession'),
            exp_caste=request.POST.get('exp_caste'),
            exp_marital_status=request.POST.get('exp_marital_status'),
            other_expectations=request.POST.get('other_expectations')
        )
        expectation.save()

        # Save Profile Photos
        photos = ProfilePhotos(
           main_photo=request.FILES['main_photo'].read() if 'main_photo' in request.FILES else None,
             photo1=request.FILES['photo1'].read() if 'photo1' in request.FILES else None,
             photo2=request.FILES['photo2'].read() if 'photo2' in request.FILES else None,
             photo3=request.FILES['photo3'].read() if 'photo3' in request.FILES else None
        
        )
        photos.save()
        try:
           user = Users(
             email=request.POST.get('email').strip().lower(),
             password=make_password(request.POST.get('password')),
             created_at=timezone.now()
             )
           user.save()
        except IntegrityError:
            messages.error(request, "This email is already registered.")
            return redirect('register')
        messages.success(request, "Registration submitted successfully!")
        return render(request, 'register.html') 
    return render(request, 'register.html')



def feedback_view(request):
    show_popup = False

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        contact = request.POST.get("contact")
        subject = request.POST.get("subject")
        message = request.POST.get("message")
        submitted_at = timezone.now()

        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO feedback (name, email, contact, subject, message, submitted_at)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, [name, email, contact, subject, message, submitted_at])

        request.session["feedback_success"] = True
        return redirect("feedback")  # redirect clears form

    if request.session.get("feedback_success"):
        show_popup = True
        del request.session["feedback_success"]  # remove the flag after showing once

    return render(request, "feedback.html", {"show_popup": show_popup})

def send_reply(request):
    receiver_name = request.GET.get("name", "Unknown")
    sender_name = request.session.get("user_name", "Guest")  # logged in user ka naam

    show_popup = False  # popup ke liye flag

    if request.method == "POST":
        message_text = request.POST.get("message")
        if message_text.strip():
            Reply.objects.create(
                sender_name=sender_name,
                receiver_name=receiver_name,
                message=message_text,
                sent_at=timezone.now()
            )
            show_popup = True  # ab popup dikha dena

    return render(request, "reply.html", {
        "receiver_name": receiver_name,
        "show_popup": show_popup
    })

def upload_photos(request):
    if request.method == 'POST':
        # 1️⃣ Get the logged-in user ID from session
        user_id = request.session.get('user_id')
        if not user_id:
            return redirect('userlogin')  # Redirect to login if not logged in

        # 2️⃣ Dictionary to store uploaded photo file names
        photo_names = {}

        # 3️⃣ Create the media/uploads folder if it doesn't exist
        upload_dir = os.path.join(settings.MEDIA_ROOT, 'uploads')
        os.makedirs(upload_dir, exist_ok=True)  # ✅ Create folder safely

        # 4️⃣ Loop through photo1 to photo5
        for i in range(1, 6):
            photo = request.FILES.get(f'photo{i}')  # get photo1, photo2, ...
            if photo:
                # 5️⃣ Create filename with user ID to make it unique
                filename = f"user_{user_id}_photo{i}_{photo.name}"

                # 6️⃣ Full file path where photo will be saved
                filepath = os.path.join(upload_dir, filename)

                # 7️⃣ Save the file in chunks
                with open(filepath, 'wb+') as destination:
                    for chunk in photo.chunks():
                        destination.write(chunk)

                # 8️⃣ Add filename to dictionary
                photo_names[f'photo{i}'] = filename
            else:
                photo_names[f'photo{i}'] = None  # If no file was uploaded

        # 9️⃣ Save file info in the database using the UserPhotos model
        UserPhotos.objects.create(
            user_id=user_id,
            photo1=photo_names['photo1'],
            photo2=photo_names['photo2'],
            photo3=photo_names['photo3'],
            photo4=photo_names['photo4'],
            photo5=photo_names['photo5'],
            uploaded_at=timezone.now()
        )

        # 🔟 Redirect to thank you page after successful upload
        return redirect('thankyou')

    # If GET request, render the upload form
    return render(request, 'uploadphotos.html')

def basic_payment(request):
    if request.method == 'POST':
        print("POST Data:", request.POST)

        payment = Payment(
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            card_number=request.POST.get('card_number'),
            expiry_date=request.POST.get('expiry_date'),
            cvv=request.POST.get('cvv'),
            plan='Basic',
            amount=599,
            payment_date=timezone.now()
        )
        payment.save()
        messages.success(request, "Basic Plan Payment Successful!")
        return redirect('thankyou')
    return render(request, 'basic_payment.html')



# View for Premium Plan Payment
def premium_payment(request):
    if request.method == 'POST':
        payment = Payment(
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            card_number=request.POST.get('card_number'),
            expiry_date=request.POST.get('expiry_date'),
            cvv=request.POST.get('cvv'),
            plan='Premium',
            amount=1500,
            payment_date=timezone.now()
        )
        payment.save()
        messages.success(request, "Premium Plan Payment Successful!")
        return redirect('thankyou')
    return render(request, 'premium_payment.html')



@csrf_exempt
def view_full_profile_payment(request):
    if request.method == 'POST':
        method = request.POST.get('method')  # 'card' or 'upi'
        profile_id = request.GET.get('id')   # from query params (?id=123)
        
        if not profile_id:
            return HttpResponse("Profile ID missing", status=400)

        if method == 'card':
            full_name = request.POST.get('name')
            card_number = request.POST.get('card')
            expiry_date = request.POST.get('expiry')
            cvv = request.POST.get('cvv')

            Viewfullprofile.objects.create(
                full_name=full_name,
                card_number=card_number,
                expiry_date=expiry_date,
                cvv=cvv,
                upi_id=None,
                profile_id=profile_id,
                method='card',
                paid_at=timezone.now()
            )

        elif method == 'upi':
            upi_id = request.POST.get('upi')

            Viewfullprofile.objects.create(
                full_name=None,
                card_number=None,
                expiry_date=None,
                cvv=None,
                upi_id=upi_id,
                profile_id=profile_id,
                method='upi',
                paid_at=timezone.now()
            )

        return redirect(f"/paysuccess/?id={profile_id}&method={method}")
    
    return render(request, 'viewfullprofile.html')



def masterpage(request):
    stories = SuccessStories.objects.all()
    reasons = WhyPerfectjodi.objects.all()
    plans = ChatPlan.objects.all()
    premium_members = PremiumMember.objects.all()
    steps = Steps.objects.all()
    footer_info = FooterSocialLink.objects.first()
    quick_links = FooterQuickLink.objects.all()
    footer_services = FooterService.objects.all() 

    # Split feature list
    for plan in plans:
        plan.feature_list = plan.features.split(',')

    return render(request, 'index.html', {
        'stories': stories,
        'reasons': reasons,
        'plans': plans,
        'premium_members': premium_members,
        'steps': steps,
        'footer_info': footer_info,
        'quick_links': quick_links,
        'footer_services': footer_services,  
    })

def why_perfectjodi_view(request):
    reasons = WhyPerfectjodi.objects.all()
    return render(request, 'whyperfectjodi.html', {'reasons': reasons})

def chat_plans_view(request):
    plans = ChatPlan.objects.all()

   
    for plan in plans:
        plan.feature_list = plan.features.split(',')

    return render(request, 'plan.html', {'plans': plans})


def premium_members_list(request):
    members = PremiumMember.objects.all()
    return render(request, 'premium_members_list.html', {'members': members})

def contact_view(request):
    contact_info = ContactInfo.objects.first()
    return render(request, 'contactus.html', {'contact_info': contact_info})




def admin_successstories(request):
    stories = SuccessStoryAdmin.objects.all().order_by('-created_at')  # latest first
    return render(request, 'successstories.html', {'stories': stories})

def profile_list(request):
    user_id = request.session.get('user_id')
    gender = request.session.get('usergender')

    print("✅ SESSION DEBUG:", user_id, gender)

    if not user_id or not gender:
        boys = list(BoyProfile.objects.filter(show_in_see_more=True, personal__is_suspended=False))
        girls = list(GirlProfile.objects.filter(show_in_see_more=True, personal__is_suspended=False))
        profiles = girls + boys
        logged_in = False  # 👈 Send to template
    else:
        logged_in = True
        if gender.lower() == 'female':
            profiles = BoyProfile.objects.filter(show_in_see_more=True, personal__is_suspended=False)
        elif gender.lower() == 'male':
            profiles = GirlProfile.objects.filter(show_in_see_more=True, personal__is_suspended=False)
        else:
            profiles = GirlProfile.objects.filter(show_in_see_more=True, personal__is_suspended=False)

    return render(request, 'profile.html', {
        'profiles': profiles,
        'logged_in': logged_in
    })


# For boyprofile.html


def boy_profile_list(request):
    if 'user_id' not in request.session or request.session.get('usergender', '').lower() != 'female':
        return redirect('profile')
    profiles = BoyProfile.objects.filter(personal__is_suspended=False)
    return render(request, 'boyprofile.html', {'profiles': profiles})


def girl_profiles_view(request):
    if 'user_id' not in request.session or request.session.get('usergender', '').lower() != 'male':
        return redirect('profile')
    profiles = GirlProfile.objects.filter(personal__is_suspended=False)
    return render(request, 'girlprofile.html', {'profiles': profiles})

# For profile.html (logout users)
def profile_all(request):
    boys = BoyProfile.objects.all()
    girls = GirlProfile.objects.all()
    profiles = list(boys) + list(girls)  # mix both if needed
    return render(request, 'profile.html', {'profiles': profiles})



def homepage_view(request):
    content = HomePageContent.objects.first()  # Get the first/only content entry
    return render(request, 'home.html', {'content': content})

def homepage_view(request):
    # Check if user is logged in
    if 'user_id' not in request.session:
        return redirect('userlogin')  # Agar session nahi hai to login page par bhej do

    content = HomePageContent.objects.first()
    cards = HomePageContent.objects.all()

    return render(request, 'home.html', {
        'content': content,
        'cards': cards,
        'user_email': request.session.get('user_email')
    })

def browse_profiles_redirect(request):
    user_id = request.session.get('user_id')
    gender = request.session.get('usergender')

    if not user_id or not gender:
        return redirect('profile')  # 🔁 Not logged in – show both

    if gender.lower() == 'female':
        return redirect('boyprofile')  # Show boys
    elif gender.lower() == 'male':
        return redirect('girlprofile')  # Show girls
    else:
        return redirect('profile')


def logout_view(request):
    request.session.flush()  # Clear all session data
    return redirect('index')  # Redirect to homepage


    
from datetime import date


def calculate_match_percentage(user_expect, profile):
    score = 0
    total = 3  # caste, marital_status, education

    # Caste matching
    if profile.caste == user_expect.exp_caste:
        score += 1

    if normalize_marital_status(profile.marital_status) == normalize_marital_status(user_expect.exp_marital_status):
        score += 1

    education_map = {
        'engineering': 'graduate',
        'medicine': 'graduate',
        'science': 'postgraduate',
        'education': 'graduate',
        'business': 'graduate',
    }

    try:
        edu = EducationProfessionalDetails.objects.get(id=profile.id)
        edu_area_lower = edu.education_area.lower() if edu.education_area else ''
        edu_qual = education_map.get(edu_area_lower, '')
        user_qual = user_expect.exp_qualification.lower()
        if edu_qual == user_qual:
            score += 1
    except EducationProfessionalDetails.DoesNotExist:
        pass

    return (score / total) * 100


def normalize_marital_status(status):
    if status.lower() in ['single', 'unmarried', 'never married']:
        return 'single'
    elif status.lower() in ['married', 'divorced', 'widowed']:
        return 'married'
    return status.lower()


def kundali_match_score(user_horoscope, profile_horoscope):
    score = 0
    total = 3

    if user_horoscope.rashi and profile_horoscope.rashi and user_horoscope.rashi.lower() == profile_horoscope.rashi.lower():
        score += 1

    if user_horoscope.manglik and profile_horoscope.manglik and user_horoscope.manglik.lower() == profile_horoscope.manglik.lower():
        score += 1

    if user_horoscope.birth_place and profile_horoscope.birth_place and user_horoscope.birth_place.lower() == profile_horoscope.birth_place.lower():
        score += 1

    return (score / total) * 100

def mymatches_view(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('userlogin')

    try:
        user = PersonalDetails.objects.get(id=user_id)
        user_expect = Expectations.objects.get(id=user_id)
        user_gender = user.gender

        try:
            user_horoscope = HoroscopeDetails.objects.get(user_id=user_id)
        except HoroscopeDetails.DoesNotExist:
            user_horoscope = None

        profiles = PersonalDetails.objects.exclude(gender=user_gender).exclude(id=user_id)
        all_matches = []

        for profile in profiles:
            # === BASE MATCH SCORE ===
            base_match = calculate_match_percentage(user_expect, profile)

            # === KUNDALI MATCH SCORE ===
            kundali_percentage = 0
            rashi_match = manglik_match = birth_place_match = False

            if user_horoscope:
                try:
                    profile_horoscope = HoroscopeDetails.objects.get(user_id=profile.id)
                    kundali_percentage = kundali_match_score(user_horoscope, profile_horoscope)

                    rashi_match = (
                        user_horoscope.rashi and profile_horoscope.rashi and
                        user_horoscope.rashi.lower() == profile_horoscope.rashi.lower()
                    )
                    manglik_match = (
                        user_horoscope.manglik and profile_horoscope.manglik and
                        user_horoscope.manglik.lower() == profile_horoscope.manglik.lower()
                    )
                    birth_place_match = (
                        user_horoscope.birth_place and profile_horoscope.birth_place and
                        user_horoscope.birth_place.lower() == profile_horoscope.birth_place.lower()
                    )
                except HoroscopeDetails.DoesNotExist:
                    pass

            # === FINAL SCORE ===
            final_score = 0.7 * base_match + 0.3 * kundali_percentage
            profile.match_percentage = round(final_score, 2)

            # === MATCH BREAKDOWN DICTIONARY ===
            match_breakdown = {
                "Caste Match": profile.caste == user_expect.exp_caste,
                "Marital Status Match": normalize_marital_status(profile.marital_status) ==
                                        normalize_marital_status(user_expect.exp_marital_status),
                "Education Match": False,  # set below
                "Rashi Match": rashi_match,
                "Manglik Match": manglik_match,
                "Birth Place Match": birth_place_match,
            }

            # === EDUCATION CHECK ===
            try:
                edu = EducationProfessionalDetails.objects.get(id=profile.id)
                profile.education_area = edu.education_area
                profile.occupation_type = edu.occupation_type

                education_map = {
                    'engineering': 'graduate',
                    'medicine': 'graduate',
                    'science': 'postgraduate',
                    'education': 'graduate',
                    'business': 'graduate',
                }
                edu_area_lower = edu.education_area.lower() if edu.education_area else ''
                edu_qual = education_map.get(edu_area_lower, '')
                user_qual = user_expect.exp_qualification.lower()
                match_breakdown["Education Match"] = (edu_qual == user_qual)

            except EducationProfessionalDetails.DoesNotExist:
                profile.education_area = 'N/A'
                profile.occupation_type = 'N/A'

            profile.match_breakdown = match_breakdown

            # === PHOTO CHECK ===
            try:
                photo = ProfilePhotos.objects.get(id=profile.id)
                profile.photo_base64 = base64.b64encode(photo.main_photo).decode('utf-8') if photo.main_photo else None
            except ProfilePhotos.DoesNotExist:
                profile.photo_base64 = None

            # === AGE CALCULATION ===
            if hasattr(profile, 'dob') and profile.dob:
                today = date.today()
                profile.age = today.year - profile.dob.year - (
                    (today.month, today.day) < (profile.dob.month, profile.dob.day)
                )
            else:
                profile.age = 'N/A'

            all_matches.append(profile)

        # === SORT DESCENDING ===
        all_matches.sort(key=lambda x: x.match_percentage, reverse=True)

        context = {
            "all_matches": all_matches
        }

        return render(request, 'mymatches.html', context)

    except Exception as e:
        print(f"Error in mymatches_view: {e}")
        raise



def send_interest(request, user_id):
    sender_id = request.session.get("user_id")   # login user
    receiver = get_object_or_404(PersonalDetails, id=user_id)

    existing = Interest.objects.filter(sender_id=sender_id, receiver=receiver).first()
    if existing:
        messages.warning(request, "⚠️ You already sent interest to this profile.")
    else:
        Interest.objects.create(sender_id=sender_id, receiver=receiver, status="Pending")
        messages.success(request, f"✅ Interest sent to {receiver.first_name} successfully!")

    return redirect("bprofiledetail", id=user_id)

from django.db.models import Min

def my_sent_interests(request):
    if not request.session.get("user_id"):
        return redirect("userlogin")
    user_id = request.session.get("user_id")

    # ✅ Har receiver ke liye sabse pehla interest select karo
    subquery = (
        Interest.objects.filter(sender_id=user_id)
        .values("receiver_id")
        .annotate(first_id=Min("id"))
    )

    # ✅ Ab un IDs ko fetch karo
    interest_ids = [row["first_id"] for row in subquery]
    interests = Interest.objects.filter(id__in=interest_ids).select_related("receiver")

    return render(request, "my_sent_interests.html", {"interests": interests})

from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Min
from .models import Interest


def my_received_interests(request):
    if not request.session.get("user_id"):
        return redirect("userlogin")
    user_id = request.session.get("user_id")

    # Har sender ka sirf ek interest (pehla wala)
    subquery = (
        Interest.objects.filter(receiver_id=user_id)
        .values("sender_id")
        .annotate(first_id=Min("id"))
    )
    interest_ids = [row["first_id"] for row in subquery]
    interests = Interest.objects.filter(id__in=interest_ids).select_related("sender")

    return render(request, "my_received_interests.html", {"interests": interests})


def update_interest_status(request, interest_id, status):
    if not request.session.get("user_id"):
        return redirect("userlogin")

    if request.method == "POST":
        interest = get_object_or_404(Interest, id=interest_id)

        # ✅ ensure ki sirf receiver hi apne interests update kar sake
        if interest.receiver_id != request.session.get("user_id"):
            return redirect("my_received_interests")

        if status in ["accepted", "rejected"]:
            interest.status = status
            interest.save()

    return redirect("my_received_interests")


def serve_photo(request, photo_id, field="main_photo"):
    photo = get_object_or_404(ProfilePhotos, id=photo_id)
    image_data = getattr(photo, field)

    if image_data:
        return HttpResponse(image_data, content_type="image/jpeg")
    else:
        with open("static/Images/default_user.png", "rb") as f:
            return HttpResponse(f.read(), content_type="image/png")




def send_message(request, receiver_id):
    if request.method == "POST":
        sender_id = request.session.get("user_id")
        sender = get_object_or_404(PersonalDetails, id=sender_id)
        receiver = get_object_or_404(PersonalDetails, id=receiver_id)

        message_text = request.POST.get("message")
        if message_text:
            Reply.objects.create(
                sender_name=f"{sender.first_name} {sender.last_name}",
                receiver_name=f"{receiver.first_name} {receiver.last_name}",
                message=message_text,
                sent_at=timezone.now()
            )
            return JsonResponse({"status":"success"})
        return JsonResponse({"status":"error"}, status=400)

    return JsonResponse({"status":"invalid method"}, status=405)

from .models import  Shortlist
def shortlist_profile(request, user_id):
    if not request.session.get("user_id"):
        return JsonResponse({"status": "error", "message": "Login required"}, status=401)

    current_user_id = request.session.get("user_id")
    current_user = get_object_or_404(PersonalDetails, id=current_user_id)
    shortlisted_user = get_object_or_404(PersonalDetails, id=user_id)

    if request.method == "POST":
        shortlist, created = Shortlist.objects.get_or_create(
            user=current_user,
            shortlisted_user=shortlisted_user
        )
        if created:
            return JsonResponse({"status": "success", "message": "Profile shortlisted!"})
        else:
            return JsonResponse({"status": "exists", "message": "Already shortlisted"})
    
    return JsonResponse({"status": "invalid"}, status=405)

import base64
from django.shortcuts import render, redirect, get_object_or_404
from .models import Shortlist, ProfilePhotos

def my_shortlist(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("userlogin")

    shortlisted_profiles = Shortlist.objects.filter(user_id=user_id).select_related("shortlisted_user")

    for entry in shortlisted_profiles:
        user = entry.shortlisted_user

        # ✅ Profile Photo
        photo_obj = ProfilePhotos.objects.filter(user=user).first()
        if photo_obj and photo_obj.main_photo:
            user.base64_photo = base64.b64encode(photo_obj.main_photo).decode("utf-8")
        else:
            user.base64_photo = None

        # ✅ Age
        user.age = None
        if user.dob:
            today = date.today()
            user.age = today.year - user.dob.year - (
                (today.month, today.day) < (user.dob.month, user.dob.day)
            )

        # ✅ Education & Occupation
        edu_obj = EducationProfessionalDetails.objects.filter(user=user).first()
        if edu_obj:
            user.education = edu_obj.education if hasattr(edu_obj, "education") else None
            user.occupation = edu_obj.occupation if hasattr(edu_obj, "occupation") else None
        else:
            user.education = None
            user.occupation = None

        # ✅ City
        addr_obj = AddressDetails.objects.filter(user=user).first()
        if addr_obj:
            user.city = addr_obj.city
        else:
            user.city = None

    return render(request, "my_shortlist.html", {"shortlisted_profiles": shortlisted_profiles})


def remove_shortlist(request, user_id):
    current_user_id = request.session.get("user_id")
    if not current_user_id:
        return redirect("userlogin")

    Shortlist.objects.filter(user_id=current_user_id, shortlisted_user_id=user_id).delete()
    return redirect("my_shortlist")



def profile_detail(request, user_id):
    user = get_object_or_404(PersonalDetails, id=user_id)

    # Kis URL se aaya hai check karna
    url_name = request.resolver_match.url_name

    # Agar URL "bprofiledetail" hai to force boy ka template use hoga
    if url_name == "bprofiledetail":
        template = "bprofiledetail.html"
    # Agar URL "gprofiledetail" hai to force girl ka template use hoga
    elif url_name == "gprofiledetail":
        template = "gprofiledetail.html"
    else:
        # Fallback gender ke basis par
        if user.gender and user.gender.lower() == "male":
            template = "bprofiledetail.html"
        else:
            template = "gprofiledetail.html"

    # Profile photo
    photo_obj = ProfilePhotos.objects.filter(user=user).first()
    base64_photo = None
    if photo_obj and photo_obj.main_photo:
        base64_photo = base64.b64encode(photo_obj.main_photo).decode("utf-8")

    # Related details
    education = EducationProfessionalDetails.objects.filter(user=user).first()
    horoscope = HoroscopeDetails.objects.filter(user=user).first()
    address = AddressDetails.objects.filter(user=user).first()
    family = FamilyBackground.objects.filter(user=user).first()
    expectations = Expectations.objects.filter(user=user).first()

    # Age calculate karna
    age = None
    if user.dob:
        today = date.today()
        age = today.year - user.dob.year - (
            (today.month, today.day) < (user.dob.month, user.dob.day)
        )

    return render(request, template, {
        "personal": user,
        "photos": photo_obj,
        "base64_photo": base64_photo,
        "education": education,
        "horoscope": horoscope,
        "address": address,
        "family": family,
        "expectations": expectations,
        "age": age,
    })



from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import ReportBlock, PersonalDetails

@csrf_exempt   # ✅ Agar aap fetch use kar rahe ho bina CSRF ke
def report_block_user(request, user_id):
    if not request.session.get("user_id"):
        return JsonResponse({"status": "error", "message": "Please login first."}, status=401)

    if request.method == "POST":
        action_type = request.POST.get("action_type")
        reason = request.POST.get("reason", "")

        try:
            reporter = PersonalDetails.objects.get(id=request.session["user_id"])
            reported_user = PersonalDetails.objects.get(id=user_id)

            obj, created = ReportBlock.objects.get_or_create(
                reporter=reporter,
                reported_user=reported_user,
                action_type=action_type,
                defaults={'reason': reason}
            )

            if not created:
                return JsonResponse({
                    "status": "exists",
                    "message": f"You already {action_type}ed this user."
                })

            return JsonResponse({
                "status": "success",
                "message": f"{action_type.capitalize()} submitted successfully!"
            })

        except PersonalDetails.DoesNotExist:
            return JsonResponse({"status": "error", "message": "User not found."})

    return JsonResponse({"status": "error", "message": "Invalid request"})


# ✅ Payment Page
def payment_page(request):
    return render(request, "payment.html")

def payment_success(request):
    if request.method == "POST":
        method = request.POST.get("method")
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")

        if method == "card":
            card = request.POST.get("card_number")
            expiry = request.POST.get("expiry")
            cvv = request.POST.get("cvv")

            if card and expiry and cvv:
                Payment.objects.create(
                    full_name=full_name,
                    email=email,
                    method="card",
                    amount=100.00,
                    card_number=card,
                    expiry_date=expiry,
                    cvv=cvv,
                    status="Success"
                )
                messages.success(request, "✅ Card Payment of ₹100 successful! Registration completed.")
                return redirect("userlogin")
            else:
                messages.error(request, "❌ Card Payment failed.")
                return redirect("payment_page")

        elif method == "upi":
            upi_id = request.POST.get("upi_id")
            if upi_id:
                Payment.objects.create(
                    full_name=full_name,
                    email=email,
                    method="upi",
                    amount=100.00,
                    upi_id=upi_id,
                    status="Success"
                )
                messages.success(request, f"✅ UPI Payment ({upi_id}) of ₹100 successful! Registration completed.")
                return redirect("userlogin")
            else:
                messages.error(request, "❌ UPI Payment failed.")
                return redirect("payment_page")

    return redirect("payment_page")



# views.py
# service/views.py
from django.shortcuts import render
from .models import PersonalDetails, Payment, PremiumMember, ReportBlock
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta

from django.db.models import Q
@login_required(login_url='/admin/login/')
def admin_dashboard(request):
    # User counts
    total_users = PersonalDetails.objects.count()
    male_users = PersonalDetails.objects.filter(
        Q(gender__iexact='Male') | Q(gender__iexact='M')
    ).count()
    female_users = PersonalDetails.objects.filter(
        Q(gender__iexact='Female') | Q(gender__iexact='F')
    ).count()
    suspended_users = PersonalDetails.objects.filter(is_suspended=True).count()

    # Payment stats
    total_payments = Payment.objects.count()
    total_revenue = Payment.objects.aggregate(Sum('amount'))['amount__sum'] or 0

    # Reports
    total_reports = ReportBlock.objects.count()

    # Contact messages
    total_contacts = Contact.objects.count()
    recent_contacts = Contact.objects.order_by('-created_at')[:5]  # <--- added

    # Recent users (last 5)
    recent_users = PersonalDetails.objects.order_by('-created_at')[:5]

    # Monthly user stats (last 6 months)
    today = timezone.now()
    month_labels, monthly_users = [], []
    for i in range(5, -1, -1):
        month_start = (today - timedelta(days=i * 30)).replace(day=1)
        month_end = (month_start + timedelta(days=31)).replace(day=1)
        month_labels.append(month_start.strftime("%b %Y"))
        count = PersonalDetails.objects.filter(
            created_at__gte=month_start, created_at__lt=month_end
        ).count()
        monthly_users.append(count)

    context = {
        'total_users': total_users,
        'male_users': male_users,
        'female_users': female_users,
        'suspended_users': suspended_users,
        'total_payments': total_payments,
        'total_revenue': total_revenue,
        'total_reports': total_reports,
        'total_contacts': total_contacts,
        'recent_users': recent_users,
        'recent_contacts': recent_contacts,  # <--- added
        'month_labels': month_labels,
        'monthly_users': monthly_users,
    }
    return render(request, 'admin_dashboard.html', context)


from django.contrib.auth import logout
from django.shortcuts import redirect
from django.urls import reverse

def custom_logout_view(request):
    logout(request)
    return redirect(reverse("admin:login"))


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ProfilePhotos, PersonalDetails

def my_account(request):
    user_id = request.session.get('user_id')
    if not user_id:
        messages.error(request, "Please login first.")
        return redirect('userlogin')

    personal = PersonalDetails.objects.filter(id=user_id).first()
    photos = ProfilePhotos.objects.filter(user=personal).first()

    if request.method == "POST":
        if "upload_photo" in request.POST and request.FILES.get("main_photo"):
            if not photos:
                photos = ProfilePhotos.objects.create(user=personal)
            photos.main_photo = request.FILES["main_photo"].read()
            photos.save()
            messages.success(request, "Profile photo uploaded successfully!")
            return redirect("my_account")

    return render(request, "my_account.html", {"photos": photos})


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact, ContactInfo

def contact_us(request):
    contact_info = ContactInfo.objects.first()  # Get info for left panel

    if request.method == "POST":
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        message_text = request.POST.get('message', '').strip()

        # Validation
        if not name or not email or not phone or not message_text:
            messages.error(request, "All fields are required.")
            return redirect('contact_us')

        if not phone.isdigit() or len(phone) != 10:
            messages.error(request, "Enter a valid 10-digit phone number.")
            return redirect('contact_us')

        try:
            Contact.objects.create(
                name=name,
                email=email,
                phone=phone,
                message=message_text
            )
            messages.success(request, "Your message has been sent successfully!")
        except Exception as e:
            messages.error(request, f"Error saving data: {e}")

        return redirect('contact_us')

    return render(request, 'contactus.html', {'contact_info': contact_info})


def search_profiles(request):
    # GET parameters
    gender = request.GET.get('gender')       # Male / Female
    age_from = request.GET.get('age_from')   # min age
    age_to = request.GET.get('age_to')       # max age
    religion = request.GET.get('religion')   # religion filter

    # Start with empty queryset
    profiles = []

    if gender == 'Male':
        profiles = BoyProfile.objects.all()
    elif gender == 'Female':
        profiles = GirlProfile.objects.all()
    else:
        # Agar gender select nahi kiya, dono show kare
        profiles = list(BoyProfile.objects.all()) + list(GirlProfile.objects.all())

    # Filter by age
    if age_from:
        profiles = [p for p in profiles if p.age >= int(age_from)]
    if age_to:
        profiles = [p for p in profiles if p.age <= int(age_to)]

    # Filter by religion
    if religion and religion != '':
        profiles = [p for p in profiles if p.religion == religion]

    # Decide template
    template = 'search_profiles.html' if gender == 'Male' else 'search_profiles.html'

    context = {
        'profiles': profiles,
        'page_gender': gender
    }

    return render(request, template, context)

def admin_reports(request):
    users = PersonalDetails.objects.all()
    feedbacks = Feedback.objects.all()
    reports = ReportBlock.objects.all()

    # Filters from GET parameters
    gender = request.GET.get('gender')
    city = request.GET.get('city')
    suspended = request.GET.get('suspended')
    min_age = request.GET.get('min_age')
    max_age = request.GET.get('max_age')
    report_city = request.GET.get('report_city')

    # Filter gender
    if gender:
        users = users.filter(gender__iexact=gender)

    # Filter city
    if city:
        users = users.filter(address__city__icontains=city)

    # Filter suspended
    if suspended == 'true':
        users = users.filter(is_suspended=True)

    # Filter age
    if min_age or max_age:
        filtered_users = []
        today = date.today()
        for user in users:
            if user.dob:
                age = today.year - user.dob.year - ((today.month, today.day) < (user.dob.month, user.dob.day))
                if (not min_age or age >= int(min_age)) and (not max_age or age <= int(max_age)):
                    filtered_users.append(user)
        users = filtered_users

    # Filter reports by reported user's city
    if report_city:
        reports = reports.filter(reported_user__address__city__icontains=report_city)

    context = {
        'users': users,
        'feedbacks': feedbacks,
        'reports': reports,
        'filters': {
            'gender': gender or '',
            'city': city or '',
            'suspended': suspended or '',
            'min_age': min_age or '',
            'max_age': max_age or '',
            'report_city': report_city or '',
        }
    }
    return render(request, 'admin/admin_reports.html', context)

def gender_report(request):
    gender = request.GET.get('gender')
    users = PersonalDetails.objects.all()
    if gender:
        users = users.filter(gender__iexact=gender)
    context = {'users': users, 'filters': {'gender': gender or ''}}
    return render(request, 'gender_report.html', context)

from datetime import date

def age_report(request):
    users = PersonalDetails.objects.all()
    today = date.today()

    selected_range = request.GET.get('age', '')  # could be '18-21' or '25'

    # Define age ranges
    age_ranges = [
        (18, 21),
        (22, 25),
        (26, 30),
        (31, 35),
        (36, 40),
        (41, 45),
        (46, 50),
        (51, 55),
        (56, 60)
    ]

    # Prepare dropdown labels
    age_range_labels = [f"{start}-{end}" for start, end in age_ranges]

    filtered_users = []

    for user in users:
        if user.dob:
            age = today.year - user.dob.year - ((today.month, today.day) < (user.dob.month, user.dob.day))
        else:
            age = None

        include_user = False

        if selected_range:
            if '-' in selected_range:
                # It's a range
                start, end = map(int, selected_range.split('-'))
                if age is not None and start <= age <= end:
                    include_user = True
            else:
                # Single age
                if age is not None and str(age) == selected_range:
                    include_user = True
        else:
            # No filter, include all
            include_user = True

        if include_user:
            filtered_users.append({
                'email': user.email,
                'gender': user.gender,
                'age': age if age is not None else 'Unknown',
                'city': user.address.first().city if user.address.exists() else '',
                'is_suspended': user.is_suspended
            })

    context = {
        'users': filtered_users,
        'age_list': age_range_labels,
        'selected_age': selected_range
    }

    return render(request, 'age_report.html', context)

def city_report(request):
    users = PersonalDetails.objects.all()
    selected_city = request.GET.get('city', '')

    city_counts = {}
    city_list = set()
    filtered_users = []

    for user in users:
        city = user.address.first().city if user.address.exists() else "Unknown"
        city_list.add(city)

        # count users per city
        city_counts[city] = city_counts.get(city, 0) + 1

        # filter logic
        if not selected_city or city == selected_city:
            filtered_users.append({
                'email': user.email,
                'gender': user.gender,
                'age': user.dob.year if user.dob else 'Unknown',
                'city': city,
                'is_suspended': user.is_suspended
            })

    context = {
        'users': filtered_users,
        'city_counts': city_counts,
        'city_list': sorted(city_list),
        'selected_city': selected_city
    }
    return render(request, 'city_report.html', context)

from django.shortcuts import render
from .models import Payment  # adjust according to your app name

def payment_report(request):
    payments = Payment.objects.all()

    # --- GET Filters ---
    selected_status = request.GET.get('status', '').strip()
    selected_method = request.GET.get('method', '').strip().lower()  # lowercase for DB match

    if selected_status:
        payments = payments.filter(status__iexact=selected_status)
    if selected_method:
        payments = payments.filter(method__iexact=selected_method)

    # --- Aggregate Calculations ---
    total_payments = payments.count()
    total_revenue = payments.aggregate(Sum('amount'))['amount__sum'] or 0

    context = {
        'payments': payments.order_by('-created_at'),
        'selected_status': selected_status,
        'selected_method': selected_method,
        'total_payments': total_payments,
        'total_revenue': total_revenue,
    }
    return render(request, 'payment_report.html', context)

def feedback_report(request):
    # Get filters from GET parameters
    search = request.GET.get('search', '').strip()
    date_from = request.GET.get('date_from', '').strip()
    date_to = request.GET.get('date_to', '').strip()

    feedbacks = Feedback.objects.all()

    # --- Apply filters ---
    if search:
        feedbacks = feedbacks.filter(
            Q(name__icontains=search) |
            Q(email__icontains=search) |
            Q(subject__icontains=search) |
            Q(message__icontains=search)
        )

    if date_from:
        feedbacks = feedbacks.filter(submitted_at__date__gte=date_from)
    if date_to:
        feedbacks = feedbacks.filter(submitted_at__date__lte=date_to)

    # --- Count total feedbacks ---
    total_feedbacks = feedbacks.count()

    context = {
        'feedbacks': feedbacks.order_by('-submitted_at'),
        'search': search,
        'date_from': date_from,
        'date_to': date_to,
        'total_feedbacks': total_feedbacks,
    }
    return render(request, 'feedback_report.html', context)

def report_block_report(request):
    # 1️⃣ Get all records
    reports = ReportBlock.objects.select_related('reporter', 'reported_user')

    # 2️⃣ Apply filters from GET parameters
    selected_action = request.GET.get('action_type', '').strip().lower()
    selected_reason = request.GET.get('reason', '').strip().lower()

    if selected_action:
        reports = reports.filter(action_type__iexact=selected_action)

    if selected_reason:
        reports = reports.filter(reason__iexact=selected_reason)

    # 3️⃣ Summary counts
    total_reports = reports.filter(action_type='report').count()
    total_blocks = reports.filter(action_type='block').count()
    total_entries = reports.count()

    # 4️⃣ Context to template
    context = {
        'reports': reports,
        'selected_action': selected_action,
        'selected_reason': selected_reason,
        'total_reports': total_reports,
        'total_blocks': total_blocks,
        'total_entries': total_entries,
    }

    return render(request, 'report_block_report.html', context)

def datewise_report(request):
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')

    users = PersonalDetails.objects.all()

    # ✅ Date Filter
    if date_from:
        users = users.filter(created_at__date__gte=date_from)
    if date_to:
        users = users.filter(created_at__date__lte=date_to)

    context = {
        'users': users,
        'date_from': date_from,
        'date_to': date_to,
    }
    return render(request, 'datewise_report.html', context)