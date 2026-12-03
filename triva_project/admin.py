from django.contrib import admin
from .models import UploadedFile , UserQuery

class UserQueryAdmin(admin.ModelAdmin):
    list_display = ('user', 'question', 'response', 'created_at')
    search_fields = ('question', 'response')
    list_filter = ('created_at',)
    ordering = ('-created_at',)

    def has_add_permission(self, request):
        # Disable the "Add" button in the admin interface
        return False

    def has_change_permission(self, request, obj=None):
        # Disable the "Change" button in the admin interface
        return False
  
admin.site.register(UploadedFile)
admin.site.register(UserQuery, UserQueryAdmin)