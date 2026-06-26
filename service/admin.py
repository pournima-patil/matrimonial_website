from django.contrib import admin
from .models import Users, Feedback, Reply, UserPhotos, Payment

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
from .models import GirlProfile
from .models import HomePageContent

from .models import PersonalDetails
from .models import Contact

@admin.register(PersonalDetails)
class PersonalDetailsAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "first_name",
        "last_name",
        "email",
        "gender",
        "dob",
        "is_suspended",
        "created_at",
    )
    list_filter = ("gender", "is_suspended")
    search_fields = ("first_name", "last_name", "email")
    ordering = ("-created_at",)

@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display = ('id', 'email',  'created_at')
    search_fields = ('email',)
    list_filter = ()


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'contact', 'subject', 'submitted_at')
    search_fields = ('name', 'email', 'subject')
    list_filter = ('submitted_at',)


@admin.register(Reply)
class ReplyAdmin(admin.ModelAdmin):
    list_display = ('sender_name', 'receiver_name', 'sent_at')
    search_fields = ('sender_name', 'receiver_name')
    list_filter = ('sent_at',)


@admin.register(UserPhotos)
class UserPhotosAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'photo1', 'photo2', 'photo3', 'photo4', 'photo5', 'uploaded_at')
    list_filter = ('uploaded_at',)






admin.site.register(SuccessStories)


@admin.register(WhyPerfectjodi)
class WhyPerfectjodiAdmin(admin.ModelAdmin):
    list_display = ('title', 'heading', 'icon', 'created_at', 'updated_at')
    search_fields = ('title', 'heading')
    list_filter = ('created_at',)

@admin.register(ChatPlan)
class ChatPlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration', 'plan_type')




@admin.register(Steps)
class StepsAdmin(admin.ModelAdmin):
    list_display = ['step_number', 'title']

@admin.register(FooterSocialLink)
class FooterSocialLinkAdmin(admin.ModelAdmin):
    list_display = ['email', 'phone']




@admin.register(FooterQuickLink)
class FooterQuickLinkAdmin(admin.ModelAdmin):
    list_display = ['title', 'url']

admin.site.register(FooterService)


@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ('address', 'office_hours', 'phone', 'email', 'telephone')
    search_fields = ('address', 'email', 'phone')



@admin.register(SuccessStoryAdmin)
class SuccessStoryAdmin(admin.ModelAdmin):
    list_display = ('couple_names', 'created_at')
    search_fields = ('couple_names',)
    ordering = ('-created_at',)




@admin.register(ProfileViewModel)
class ProfileViewModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'image')  # Show these fields in the admin list view
    search_fields = ('name',)
    list_filter = ('age',)

from django.contrib import admin
from .models import BoyProfile, GirlProfile

@admin.register(BoyProfile)
class BoyProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'education', 'location', 'image', 'show_in_see_more')
    list_filter = ('show_in_see_more', 'education', 'location')
    search_fields = ('name', 'education', 'location')


@admin.register(GirlProfile)
class GirlProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'education', 'location', 'image', 'show_in_see_more')
    list_filter = ('show_in_see_more', 'education', 'location')
    search_fields = ('name', 'education', 'location')




@admin.register(HomePageContent)
class HomePageContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'welcome_text', 'button_text', 'button_link')
    search_fields = ('title', 'welcome_text')


from django.contrib import admin
from django.db.models import Q, Count
from .models import ReportBlock, PersonalDetails

@admin.register(ReportBlock)
class ReportBlockAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "reporter_name",
        "reported_name",
        "action_type",
        "reason",
        "report_count_for_user",
        "is_suspended_status",  # ✅ Add this
        "created_at",
    )
    list_filter = ("action_type", "created_at")
    search_fields = (
        "reporter__first_name",
        "reporter__last_name",
        "reported_user__first_name",
        "reported_user__last_name",
        "reason",
    )
    ordering = ("-created_at",)
    readonly_fields = ("created_at",)

    actions = [
        "suspend_reported_user",
        "unsuspend_reported_user",
        "ignore_reports",
        "auto_suspend_users"
    ]

    # --- Existing methods ---
    def reporter_name(self, obj):
        return f"{obj.reporter.first_name} {obj.reporter.last_name}"
    reporter_name.short_description = "Reporter"

    def reported_name(self, obj):
        return f"{obj.reported_user.first_name} {obj.reported_user.last_name}"
    reported_name.short_description = "Reported User"

    def report_count_for_user(self, obj):
        return ReportBlock.objects.filter(
            reported_user=obj.reported_user,
            action_type=ReportBlock.REPORT
        ).count()
    report_count_for_user.short_description = "Total Reports"

    # ✅ Suspended status column
    def is_suspended_status(self, obj):
        return obj.reported_user.is_suspended
    is_suspended_status.boolean = True
    is_suspended_status.short_description = "Suspended?"

    # --- Actions ---
    def suspend_reported_user(self, request, queryset):
        count = 0
        for report in queryset:
            user = report.reported_user
            if not user.is_suspended:
                user.is_suspended = True
                user.save()
                count += 1
        self.message_user(request, f"🚫 {count} user(s) suspended successfully.")
    suspend_reported_user.short_description = "Suspend reported user(s)"

    def unsuspend_reported_user(self, request, queryset):
        count = 0
        for report in queryset:
            user = report.reported_user
            if user.is_suspended:
                user.is_suspended = False
                user.save()
                count += 1
        self.message_user(request, f"✅ {count} user(s) unsuspended successfully.")
    unsuspend_reported_user.short_description = "Unsuspend reported user(s)"

    def ignore_reports(self, request, queryset):
        deleted_count = queryset.count()
        queryset.delete()
        self.message_user(request, f"❌ {deleted_count} report(s) ignored/deleted.")
    ignore_reports.short_description = "Ignore/Delete selected reports"

    def auto_suspend_users(self, request, queryset):
        suspended = 0
        for report in queryset:
            user = report.reported_user
            total_reports = ReportBlock.objects.filter(
                reported_user=user,
                action_type=ReportBlock.REPORT
            ).count()
            if total_reports >= 3 or report.reason in ["fraud", "fake"]:
                if not user.is_suspended:
                    user.is_suspended = True
                    user.save()
                    suspended += 1
        self.message_user(request, f"⚠️ Auto-suspended {suspended} user(s).")
    auto_suspend_users.short_description = "🔒 Auto Suspend (3+ reports or serious reason)"


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "method", "amount", "status", "created_at")
    list_filter = ("method", "status", "created_at")
    search_fields = ("full_name", "email", "upi_id", "card_number")


# ---------------------------
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('created_at',)
   