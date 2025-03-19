from django.contrib import admin

# Register your models here.
# users/admin.py
# users/admin.py
'''from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Student, Teacher, Parent, SchoolAdmin, Admin, SchoolClass, School

# Custom admin interface for CustomUser
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'is_staff', 'is_active']

admin.site.register(CustomUser, CustomUserAdmin)

# Register the models that inherit from CustomUser
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['username', 'year_group', 'teacher_id']

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['username']

@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = ['username', 'student_id']

@admin.register(SchoolAdmin)
class SchoolAdminAdmin(admin.ModelAdmin):
    list_display = ['username', 'school_id']

@admin.register(Admin)
class AdminAdmin(admin.ModelAdmin):
    list_display = ['username']

# Register other models
admin.site.register(SchoolClass)
admin.site.register(School)

'''

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.hashers import make_password
from .models import CustomUser, Student, Teacher, Parent, SchoolAdmin, Admin, SchoolClass, School

class StudentAdmin(UserAdmin):
    model = Student
    list_display = ['username', 'year_group']
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Student information', {'fields':  ('year_group', 'school_class', 'teacher_id', 'school_id')}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ('Student information', {'fields':  ('year_group', 'school_class', 'teacher_id', 'school_id')}),
    )
    verbose_name = 'Student'

    # Override save_model to hash the password before saving
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)  # Hash the password
        elif obj.password and not obj.password.startswith('pbkdf2_sha256$'):  # Check if the password is plain text
            obj.password = make_password(obj.password)  # Hash the password
        super().save_model(request, obj, form, change)

class TeacherAdmin(UserAdmin):
    model = Teacher
    list_display = ['username', 'teacher_id']
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Teacher information', {'fields': ('teacher_id', 'school_id')}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ('Teacher information', {'fields': ('teacher_id', 'school_id')}),
    )
    verbose_name = 'Teacher'

    # Override save_model to hash the password before saving
    def save_model(self, request, obj, form, change):
        if obj.password and not obj.password.startswith('pbkdf2_sha256$'):
            obj.password = make_password(obj.password)
        super().save_model(request, obj, form, change)

class ParentAdmin(UserAdmin):
    model = Parent
    list_display = ['username', 'parent_id']
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Parent information', {'fields': ('parent_id', 'student_id')}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ('Parent information', {'fields': ('parent_id', 'student_id')}),
    )
    verbose_name = 'Parent'

    def save_model(self, request, obj, form, change):
        if obj.password and not obj.password.startswith('pbkdf2_sha256$'):
            obj.password = make_password(obj.password)
        super().save_model(request, obj, form, change)

class SchoolAdminAdmin(UserAdmin):
    model = SchoolAdmin
    list_display = ['username', 'school_admin_id']
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('School Admin information', {'fields': ('school_admin_id', 'school_id')}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ('School Admin information', {'fields': ('school_admin_id', 'school_id')}),
    )
    verbose_name = 'School Admin'

    def save_model(self, request, obj, form, change):
        if obj.password and not obj.password.startswith('pbkdf2_sha256$'):
            obj.password = make_password(obj.password)
        super().save_model(request, obj, form, change)

class AdminAdmin(UserAdmin):
    model = Admin
    list_display = ['username', 'admin_id']
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Admin information', {'fields': ('admin_id',)}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ('Admin information', {'fields': ('admin_id',)}),
    )
    verbose_name = 'Admin'

    def save_model(self, request, obj, form, change):
        if obj.password and not obj.password.startswith('pbkdf2_sha256$'):
            obj.password = make_password(obj.password)
        super().save_model(request, obj, form, change)

# Register models with their corresponding admin classes
admin.site.register(CustomUser)
admin.site.register(Student, StudentAdmin)
admin.site.register(Teacher, TeacherAdmin)
admin.site.register(Parent, ParentAdmin)
admin.site.register(SchoolAdmin, SchoolAdminAdmin)
admin.site.register(Admin, AdminAdmin)
admin.site.register(SchoolClass)
admin.site.register(School)


# Register your models here.


# Register your models here


 # Replace with the actual password
