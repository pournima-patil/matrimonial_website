from django.shortcuts import render, redirect
from django.db import connection
import os
from django.conf import settings
from django.utils import timezone
from service import Users
from django.contrib import messages
from django.http import HttpResponse
from datetime import datetime
from service import Reply
from service import UserPhotos
from service import Payment
from django.shortcuts import render, get_object_or_404
from service import UserProfile
from service import Viewfullprofile
from django.views.decorators.csrf import csrf_exempt
from service import Viewfullprofile
from service import SuccessStories
from service import WhyPerfectjodi
from service import ChatPlan
from service import PremiumMember
from service import Steps
from service import FooterSocialLink
from service import FooterQuickLink
from service import FooterService
from service import ContactInfo
from service import ContactInfo
from service import SuccessStoryAdmin
from service import ProfileViewModel
from service import BoyProfile
from service import GirlProfile
from django.db import IntegrityError
import base64
from datetime import date
from service import HomePageContent
from django.contrib.auth.hashers import make_password, check_password
from service import (
    PersonalDetails,
    HoroscopeDetails,
    EducationProfessionalDetails,
    AddressDetails,
    FamilyBackground,
    Expectations,
    ProfilePhotos
)
from service import  Interest

#def masterPage(request):
 #   return render(request,"index.html")

def about(request):
    return render(request,"about.html")

def contactus(request):
    return render(request,"contactus.html")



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
    return render(request,"viewedme.html")

def viewfullprofile(request):
    return render(request,"viewfullprofile.html")

def bprofiledetail(request):
    return render(request,"bprofiledetail.html")

def editprofile(request):
    return render(request,"editprofile.html")

def gprofiledetail(request):
    user_id = request.GET.get('id')
    if not user_id:
        return render(request, "error.html", {'message': "Profile ID missing."})
    
    profile = get_object_or_404(GirlProfile, id=user_id)
    context = {
        'girl': profile,
    }
    return render(request,"gprofiledetail.html")

def inbox(request):
    return render(request,"inbox.html")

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
    if request.method == 'POST':
        email = request.POST.get('email').strip().lower()
        password = request.POST.get('password')

        try:
            user = PersonalDetails.objects.get(email=email)  # use PersonalDetails model

            # If passwords are stored plain (not recommended):
            if password == user.password:
                request.session['user_id'] = user.id
                request.session['user_name'] = user.first_name  # or fullname if you have
                request.session['usergender'] = user.gender
                return redirect('home')
            else:
                messages.error(request, "Incorrect password.")
                return redirect('userlogin')

        except PersonalDetails.DoesNotExist:
            messages.error(request, "Email not found.")
            return redirect('userlogin')

    return render(request, 'userlogin.html')


def register_view(request):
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
    receiver_name = request.GET.get('name', 'Unknown')  # Get name from URL
    show_popup = False

    if request.method == 'POST':
        sender_name = "Admin"
        message = request.POST.get('message')
        sent_at = timezone.now()

        if receiver_name and message:
            Reply.objects.create(
                sender_name=sender_name,
                receiver_name=receiver_name,
                message=message,
                sent_at=sent_at
            )
            request.session['reply_success'] = True
            return redirect(f'/reply.html?name={receiver_name}')  # Redirect to same page

    if request.session.get('reply_success'):
        show_popup = True
        del request.session['reply_success']  # Remove after showing once

    return render(request, 'reply.html', {
        'receiver_name': receiver_name,
        'show_popup': show_popup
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

def show_profile_detail(request, profile_id):
    profile = get_object_or_404(UserProfile, id=profile_id)
    return render(request, 'profile_detail.html', {'profile': profile})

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
        boys = list(BoyProfile.objects.filter(show_in_see_more=True))
        girls = list(GirlProfile.objects.filter(show_in_see_more=True))
        profiles = girls + boys
        logged_in = False  # 👈 Send to template
    else:
        logged_in = True  # 👈 Send to template
        if gender.lower() == 'female':
            profiles = BoyProfile.objects.filter(show_in_see_more=True)
        elif gender.lower() == 'male':
            profiles = GirlProfile.objects.filter(show_in_see_more=True)
        else:
            profiles = GirlProfile.objects.filter(show_in_see_more=True)

    return render(request, 'profile.html', {
        'profiles': profiles,
        'logged_in': logged_in  # 👈 Very important
    })


def boy_profile_list(request):
    if 'user_id' not in request.session or request.session.get('usergender', '').lower() != 'female':
        return redirect('profile')
    return render(request, 'boyprofile.html', {'profiles': BoyProfile.objects.all()})

def girl_profiles_view(request):
    if 'user_id' not in request.session or request.session.get('usergender', '').lower() != 'male':
        return redirect('profile')
    return render(request, 'girlprofile.html', {'profiles': GirlProfile.objects.all()})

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
    content = HomePageContent.objects.first()  # Hero section data
    cards = HomePageContent.objects.all()      # Dashboard cards (all entries)

    return render(request, 'home.html', {
        'content': content,
        'cards': cards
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
    return redirect('home')  # Redirect to homepage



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

        best_matches = []
        good_matches = []
        no_matches = []

        for profile in profiles:
            base_match = calculate_match_percentage(user_expect, profile)

            kundali_percentage = 0
            rashi_match = manglik_match = birth_place_match = False

            if user_horoscope:
                try:
                    profile_horoscope = HoroscopeDetails.objects.get(user_id=profile.id)
                    kundali_percentage = kundali_match_score(user_horoscope, profile_horoscope)

                    rashi_match = (user_horoscope.rashi and profile_horoscope.rashi and
                                   user_horoscope.rashi.lower() == profile_horoscope.rashi.lower())
                    manglik_match = (user_horoscope.manglik and profile_horoscope.manglik and
                                     user_horoscope.manglik.lower() == profile_horoscope.manglik.lower())
                    birth_place_match = (user_horoscope.birth_place and profile_horoscope.birth_place and
                                         user_horoscope.birth_place.lower() == profile_horoscope.birth_place.lower())
                except HoroscopeDetails.DoesNotExist:
                    kundali_percentage = 0

            final_score = 0.7 * base_match + 0.3 * kundali_percentage
            profile.match_percentage = round(final_score, 2)

            # Add kundali match details to profile for template
            profile.kundali_rashi_match = rashi_match
            profile.kundali_manglik_match = manglik_match
            profile.kundali_birth_place_match = birth_place_match

            try:
                edu = EducationProfessionalDetails.objects.get(id=profile.id)
                profile.education_area = edu.education_area
                profile.occupation_type = edu.occupation_type
            except EducationProfessionalDetails.DoesNotExist:
                profile.education_area = 'N/A'
                profile.occupation_type = 'N/A'

            try:
                photo = ProfilePhotos.objects.get(id=profile.id)
                if photo.main_photo:
                    profile.photo_base64 = base64.b64encode(photo.main_photo).decode('utf-8')
                else:
                    profile.photo_base64 = None
            except ProfilePhotos.DoesNotExist:
                profile.photo_base64 = None

            if hasattr(profile, 'dob') and profile.dob:
                today = date.today()
                profile.age = today.year - profile.dob.year - ((today.month, today.day) < (profile.dob.month, profile.dob.day))
            else:
                profile.age = 'N/A'

            if profile.match_percentage >= 80:
                best_matches.append(profile)
            elif profile.match_percentage >= 50:
                good_matches.append(profile)
            else:
                no_matches.append(profile)

        context = {
            'best_matches': best_matches,
            'good_matches': good_matches,
            'no_matches': no_matches,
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

def send_interest(request, user_id):
    sender_id = request.session.get("user_id")   # login user
    receiver = get_object_or_404(PersonalDetails, id=user_id)

    existing = Interest.objects.filter(sender_id=sender_id, receiver=receiver).first()
    if existing:
        messages.warning(request, "⚠️ You already sent interest to this profile.")
    else:
        Interest.objects.create(sender_id=sender_id, receiver=receiver, status="Pending")
        messages.success(request, f"✅ Interest sent to {receiver.first_name} successfully!")

    return redirect("gprofiledetail", id=user_id)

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


def my_received_interests(request):
    if not request.session.get("user_id"):
        return redirect("userlogin")
    user_id = request.session.get("user_id")

    # ✅ Har sender ke liye sabse pehla interest select karo
    subquery = (
        Interest.objects.filter(receiver_id=user_id)
        .values("sender_id")
        .annotate(first_id=Min("id"))
    )

    # ✅ Ab un IDs ko fetch karo
    interest_ids = [row["first_id"] for row in subquery]
    interests = Interest.objects.filter(id__in=interest_ids).select_related("sender")

    return render(request, "my_received_interests.html", {"interests": interests})


