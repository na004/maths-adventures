from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.hashers import make_password
from .models import CustomUser, Student, Teacher, Parent, SchoolAdmin, SchoolClass, School

class StudentAdmin(UserAdmin):
    model = Student
    list_display = ['username', 'year_group']
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Student information', {'fields':  ('year_group', 'school_class', 'school_id', 'total_points', 'net_points')}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ('Student information', {'fields':  ('year_group', 'school_class', 'school_id', 'total_points', 'net_points')}),
    )
    verbose_name = 'Student'

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        elif obj.password and not obj.password.startswith('pbkdf2_sha256$'):
            obj.password = make_password(obj.password)
        super().save_model(request, obj, form, change)

class TeacherAdmin(UserAdmin):
    model = Teacher
    list_display = ['username']
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Teacher information', {'fields': ( 'school_id',)}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ('Teacher information', {'fields': ('school_id',)}),
    )
    verbose_name = 'Teacher'

    def save_model(self, request, obj, form, change):
        if obj.password and not obj.password.startswith('pbkdf2_sha256$'):
            obj.password = make_password(obj.password)
        super().save_model(request, obj, form, change)

class ParentAdmin(UserAdmin):
    model = Parent
    list_display = ['username']

    add_fieldsets = UserAdmin.add_fieldsets
    fieldsets = UserAdmin.fieldsets
    verbose_name = 'Parent'

    def save_model(self, request, obj, form, change):
        if obj.password and not obj.password.startswith('pbkdf2_sha256$'):
            obj.password = make_password(obj.password)
        super().save_model(request, obj, form, change)

class SchoolAdminAdmin(UserAdmin):
    model = SchoolAdmin
    list_display = ['username']
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('School Admin information', {'fields': ('school_id',)}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ('School Admin information', {'fields': ('school_id',)}),
    )
    verbose_name = 'School Admin'

    def save_model(self, request, obj, form, change):
        if obj.password and not obj.password.startswith('pbkdf2_sha256$'):
            obj.password = make_password(obj.password)
        super().save_model(request, obj, form, change)

admin.site.register(CustomUser)
admin.site.register(Student, StudentAdmin)
admin.site.register(Teacher, TeacherAdmin)
admin.site.register(Parent, ParentAdmin)
admin.site.register(SchoolAdmin, SchoolAdminAdmin)
admin.site.register(SchoolClass)
admin.site.register(School)
