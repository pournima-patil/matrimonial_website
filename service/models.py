from django.db import models

from datetime import date



class Users(models.Model):
    id = models.AutoField(primary_key=True)
    email = models.CharField(unique=True, max_length=255)
    password = models.CharField(max_length=255)
    created_at = models.DateTimeField(blank=True, null=True)

    

    class Meta:
        managed = False
        db_table = 'users'        

class Feedback(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    subject = models.CharField(max_length=255)
    message = models.TextField()
    submitted_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'feedback'

class Reply(models.Model):
    sender_name = models.CharField(max_length=100, blank=True, null=True)
    receiver_name = models.CharField(max_length=100, blank=True, null=True)
    message = models.TextField()
    sent_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'reply'

class UserPhotos(models.Model):
    user_id = models.IntegerField()
    photo1 = models.CharField(max_length=255, blank=True, null=True)
    photo2 = models.CharField(max_length=255, blank=True, null=True)
    photo3 = models.CharField(max_length=255, blank=True, null=True)
    photo4 = models.CharField(max_length=255, blank=True, null=True)
    photo5 = models.CharField(max_length=255, blank=True, null=True)
    uploaded_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'user_photos'


class Payment(models.Model):
      full_name = models.CharField(max_length=100, blank=True, null=True)
      email = models.CharField(max_length=255, blank=True, null=True)
      card_number = models.CharField(max_length=255, blank=True, null=True)
      expiry_date = models.CharField(max_length=10, blank=True, null=True)
      cvv = models.CharField(max_length=10, blank=True, null=True)
      plan = models.CharField(max_length=10, blank=True, null=True)
      amount = models.IntegerField(blank=True, null=True)
      payment_date = models.DateTimeField(blank=True, null=True)

      class Meta:
        managed = False
        db_table = 'payment'

class UserProfile(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    height = models.CharField(max_length=10)
    education = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    religion = models.CharField(max_length=50)
    caste = models.CharField(max_length=50)
    image = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'user_profile'

class Viewfullprofile(models.Model):
    full_name = models.CharField(max_length=100, blank=True, null=True)
    card_number = models.CharField(max_length=19, blank=True, null=True)
    expiry_date = models.CharField(max_length=5, blank=True, null=True)
    cvv = models.CharField(max_length=3, blank=True, null=True)
    upi_id = models.CharField(max_length=50, blank=True, null=True)
    profile_id = models.IntegerField()
    method = models.CharField(max_length=10)
    paid_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'viewfullprofile'


class SuccessStories(models.Model):
    couple_names = models.CharField(max_length=255)
    message = models.TextField()
    image_path = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'success_stories'

class WhyPerfectjodi(models.Model):
    title = models.CharField(max_length=100)
    heading = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    icon = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'why_perfectjodi'



class ChatPlan(models.Model):
    PLAN_TYPES = [
        ('lite', 'Chat Lite'),
        ('plus', 'Chat Plus'),
        ('premium', 'Chat Premium'),
        ('elite', 'Elite Connect'),
    ]

    name = models.CharField(max_length=100)  # Example: Chat Lite
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Example: 99.00
    duration = models.CharField(max_length=50)  # Example: 7 Days, 1 Month
    features = models.TextField()  # You can store all features in one field, separated by comma or newline
    plan_type = models.CharField(max_length=20, choices=PLAN_TYPES)

    def __str__(self):
        return f"{self.name} ({self.duration})"

    class Meta:
        db_table = "ChatPlans"


class PremiumMember(models.Model):
    profile_id = models.CharField(primary_key=True, max_length=20, unique=True)
    age = models.IntegerField()
    religion = models.CharField(max_length=50)
    city = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/', default='images/default.jpg')

    def __str__(self):
        return f"{self.profile_id} - {self.age}, {self.religion}, {self.city}, {self.profession}"

    class Meta:
        db_table = "PremiumMembers"


class Steps(models.Model):
    step_number = models.PositiveIntegerField()
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='step_images/')

    class Meta:
        ordering = ['step_number']
        db_table = 'steps'

    def __str__(self):
        return f"{self.step_number}. {self.title}"
    
class FooterSocialLink(models.Model):
    facebook_url = models.URLField("Facebook Link", blank=True, null=True)
    whatsapp_url = models.URLField("WhatsApp Link", blank=True, null=True)
    instagram_url = models.URLField("Instagram Link", blank=True, null=True)

    address = models.TextField("Address")
    phone = models.CharField("Mobile Number", max_length=20)
    landline = models.CharField("Landline Number", max_length=20, blank=True, null=True)
    email = models.EmailField("Email ID")

    class Meta:
        db_table = 'footer_social_link'
        verbose_name = "Footer Social Link"
        verbose_name_plural = "Footer Social Links"

    def __str__(self):
        return "Footer Info: " + self.email
    
class FooterQuickLink(models.Model):
    title = models.CharField(max_length=100)
    url = models.CharField(max_length=255)

    class Meta:
        db_table = 'footer_quick_links'

    def __str__(self):
        return self.title
    

class FooterService(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        db_table = 'footer_services'

    def __str__(self):
        return self.name
    
class ContactInfo(models.Model):
    address = models.TextField()
    office_hours = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    telephone = models.CharField(max_length=20)

    class Meta:
        db_table = 'contact_info'  # optional: use your table name
        verbose_name = 'Contact Information'
        verbose_name_plural = 'Contact Information'

    def __str__(self):
        return f"Contact Info - {self.phone}"
    
class SuccessStoryAdmin(models.Model):
    couple_names = models.CharField(max_length=255)
    message = models.TextField()
    image_path = models.CharField(max_length=255)  # or use ImageField if using media uploads
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.couple_names

    class Meta:
        db_table = 'admin_successstories' 


class ProfileViewModel(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    image = models.ImageField(upload_to='profile_images/')  # or use CharField for static paths

    class Meta:
        db_table = 'user_profiles'

    def __str__(self):
        return self.name
    

    






class HomePageContent(models.Model):
    # HERO SECTION FIELDS
    welcome_text = models.CharField(max_length=200)
    marquee_text = models.CharField(max_length=300)
    marquee_image = models.ImageField(upload_to='hero_images/')

    # DASHBOARD CARD FIELDS
    title = models.CharField(max_length=100)
    description = models.TextField()
    button_text = models.CharField(max_length=50)
    button_link = models.URLField()
    image = models.ImageField(upload_to='dashboard_cards/', blank=True, null=True)

    def __str__(self):
        return f"{self.title} | Hero: {self.welcome_text[:20]}"

    class Meta:
        db_table = 'homepage_content'

        

class PersonalDetails(models.Model):
    profile_for = models.CharField(max_length=20, blank=True, null=True)
    gender = models.CharField(max_length=10, null=True, blank=True)
    first_name = models.CharField(max_length=50, blank=True, null=True)
    middle_name = models.CharField(max_length=50, blank=True, null=True)
    last_name = models.CharField(max_length=50, blank=True, null=True)
    email = models.CharField(unique=True, max_length=100)
    password = models.CharField(max_length=255)
    dob = models.DateField(blank=True, null=True)
    religion = models.CharField(max_length=50, blank=True, null=True)  # <-
    caste = models.CharField(max_length=50, blank=True, null=True)
    sub_caste = models.CharField(max_length=50, blank=True, null=True)
    marital_status = models.CharField(max_length=20, blank=True, null=True)
    height_feet = models.IntegerField(blank=True, null=True)
    height_inches = models.IntegerField(blank=True, null=True)
    weight = models.FloatField(blank=True, null=True)
    blood_group = models.CharField(max_length=3, blank=True, null=True)
    complexion = models.CharField(max_length=20, blank=True, null=True)
    disability = models.CharField(max_length=10, blank=True, null=True)
    disability_detail = models.CharField(max_length=100, blank=True, null=True)
    diet = models.CharField(max_length=30, blank=True, null=True)
    spectacles = models.CharField(max_length=10, blank=True, null=True)
    lens = models.CharField(max_length=10, blank=True, null=True)
    personality = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    
    is_suspended = models.BooleanField(default=False)

    class Meta:
        managed = False
        db_table = 'personal_details'

class BoyProfile(models.Model):
    RELIGION_CHOICES = [
        ('Hindu', 'Hindu'),
        ('Muslim', 'Muslim'),
        ('Christian', 'Christian'),
        ('Sikh', 'Sikh'),
        ('Jain', 'Jain'),
        ('Buddhist', 'Buddhist'),
        ('Other', 'Other'),
    ]

    personal = models.OneToOneField(
        PersonalDetails,
        on_delete=models.CASCADE,
        related_name="boy_profile",
        db_column="personal_id",
        null=True,
        blank=True
    )
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    image = models.CharField(max_length=200)  # Path to static image like 'static/images/boy1.jpg'
    education = models.CharField(max_length=150, null=True, blank=True)
    location = models.CharField(max_length=100, null=True, blank=True)
    religion = models.CharField(max_length=50, choices=RELIGION_CHOICES, null=True, blank=True)  # ✅ Added
    show_in_see_more = models.BooleanField(default=False)

    class Meta:
        db_table = 'boy_profiles'

    def __str__(self):
        return self.name


class GirlProfile(models.Model):
    RELIGION_CHOICES = [
        ('Hindu', 'Hindu'),
        ('Muslim', 'Muslim'),
        ('Christian', 'Christian'),
        ('Sikh', 'Sikh'),
        ('Jain', 'Jain'),
        ('Buddhist', 'Buddhist'),
        ('Other', 'Other'),
    ]

    personal = models.OneToOneField(
        PersonalDetails,
        on_delete=models.CASCADE,
        related_name="girl_profile",
        db_column="personal_id",
        null=True,
        blank=True
    )
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    image = models.CharField(max_length=200)
    education = models.CharField(max_length=150, null=True, blank=True)
    location = models.CharField(max_length=100, null=True, blank=True)
    religion = models.CharField(max_length=50, choices=RELIGION_CHOICES, null=True, blank=True)  # ✅ Added
    show_in_see_more = models.BooleanField(default=False)

    class Meta:
        db_table = 'girl_profiles'

    def __str__(self):
        return self.name

    
class HoroscopeDetails(models.Model):
    user = models.ForeignKey(PersonalDetails, on_delete=models.CASCADE)
    birth_time = models.TimeField(null=True, blank=True)
    birth_place = models.CharField(max_length=100, null=True, blank=True)
    rashi = models.CharField(max_length=50, null=True, blank=True)
    manglik = models.CharField(
        max_length=3,
        choices=[('Yes', 'Yes'), ('No', 'No')],
        default='No'
    )

    class Meta:
        db_table = 'horoscope_details'



class EducationProfessionalDetails(models.Model):
    user = models.ForeignKey(
        PersonalDetails,
        on_delete=models.CASCADE,
        related_name='education_professional'
    )
    education_area = models.CharField(max_length=50, blank=True, null=True)
    education_details = models.CharField(max_length=255, blank=True, null=True)
    occupation_type = models.CharField(max_length=100, blank=True, null=True)
    occupation_details = models.CharField(max_length=255, blank=True, null=True)
    income = models.CharField(max_length=50, blank=True, null=True)
    working_location = models.CharField(max_length=100, blank=True, null=True)
   
    class Meta:
        db_table = 'education_professional_details'


class AddressDetails(models.Model):
    user = models.ForeignKey(
        PersonalDetails,
        on_delete=models.CASCADE,
        related_name='address'
    )
    id_proof_number = models.CharField(max_length=50, blank=True, null=True)
    state = models.CharField(max_length=50, blank=True, null=True)
    district = models.CharField(max_length=50, blank=True, null=True)
    taluka = models.CharField(max_length=50, blank=True, null=True)
    city = models.CharField(max_length=50, blank=True, null=True)
    mobile_no = models.CharField(max_length=15, blank=True, null=True)
    email = models.CharField(max_length=100)
    full_address = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'address_details'


class FamilyBackground(models.Model):
    user = models.ForeignKey(
        PersonalDetails,
        on_delete=models.CASCADE,
        related_name='family_background'
    )
    father_name = models.CharField(max_length=100, blank=True, null=True)
    mother_name = models.CharField(max_length=100, blank=True, null=True)
    father_occupation = models.CharField(max_length=100, blank=True, null=True)
    mother_occupation = models.CharField(max_length=100, blank=True, null=True)
    brothers = models.IntegerField(blank=True, null=True)
    sisters = models.IntegerField(blank=True, null=True)

    class Meta:
        db_table = 'family_background'


class Expectations(models.Model):
    user = models.ForeignKey(
        PersonalDetails,
        on_delete=models.CASCADE,
        related_name='expectations'
    )
    exp_qualification = models.CharField(max_length=100, blank=True, null=True)
    exp_profession = models.CharField(max_length=100, blank=True, null=True)
    exp_caste = models.CharField(max_length=100, blank=True, null=True)
    exp_marital_status = models.CharField(max_length=9, blank=True, null=True)
    other_expectations = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'expectations'


class ProfilePhotos(models.Model):
    user = models.ForeignKey(
        PersonalDetails,
        on_delete=models.CASCADE,
        related_name='photos'
    )
    main_photo = models.BinaryField(blank=True, null=True)
    photo1 = models.BinaryField(blank=True, null=True)
    photo2 = models.BinaryField(blank=True, null=True)
    photo3 = models.BinaryField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'profile_photos'



    
class Interest(models.Model):
    sender = models.ForeignKey('PersonalDetails', models.DO_NOTHING)
    receiver = models.ForeignKey('PersonalDetails', models.DO_NOTHING, related_name='interest_receiver_set')
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[('pending', 'Pending'), ('accepted', 'Accepted'), ('rejected', 'Rejected')],
        default='pending'
    )

    class Meta:
        db_table = 'interest'
        constraints = [
            models.UniqueConstraint(fields=['sender', 'receiver'], name='unique_interest')
        ]

from django.utils import timezone
class Shortlist(models.Model):
    user = models.ForeignKey(PersonalDetails, on_delete=models.CASCADE, related_name="shortlisted_by")
    shortlisted_user = models.ForeignKey(PersonalDetails, on_delete=models.CASCADE, related_name="shortlisted_profiles")
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("user", "shortlisted_user")  # एक user same profile बार-बार shortlist ना कर सके
        db_table = "shortlist"


class ReportBlock(models.Model):
    REPORT = "report"
    BLOCK = "block"
    ACTION_CHOICES = [
        (REPORT, "Report"),
        (BLOCK, "Block"),
    ]

    REASON_CHOICES = [
        ("abuse", "Abuse / Abusing"),
        ("fake", "Fake Profile"),
        ("fraud", "Fraud / Scam"),
        ("other", "Other"),
    ]

    reporter = models.ForeignKey(
        PersonalDetails,
        on_delete=models.CASCADE,
        related_name="reports_made"
    )
    reported_user = models.ForeignKey(
        PersonalDetails,
        on_delete=models.CASCADE,
        related_name="reports_received"
    )
    action_type = models.CharField(max_length=10, choices=ACTION_CHOICES)
    reason = models.CharField(max_length=50, choices=REASON_CHOICES, blank=True, null=True)  # ✅ fixed
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "report_block"
        unique_together = ("reporter", "reported_user", "action_type")
        ordering = ["-created_at"]


class Payment(models.Model):
    PAYMENT_METHODS = (
        ('card', 'Card'),
        ('upi', 'UPI'),
    )

    full_name = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    method = models.CharField(max_length=10, choices=PAYMENT_METHODS)
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=100.00)

    # For Card
    card_number = models.CharField(max_length=20, blank=True, null=True)
    expiry_date = models.CharField(max_length=10, blank=True, null=True)
    cvv = models.CharField(max_length=5, blank=True, null=True)

    # For UPI
    upi_id = models.CharField(max_length=50, blank=True, null=True)

    status = models.CharField(max_length=20, default="Success")  # Success / Failed
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "payment"   # 👈 Django ko bata diya ki table ka naam 'payment' hai

    def __str__(self):
        return f"{self.method.upper()} - ₹{self.amount} - {self.status}"



class Contact(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)  # auto timestamp

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'contact'