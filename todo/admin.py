from django.contrib import admin
from .models import *
# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'kurs')  
    list_filter = ('kurs',)                        
    search_fields = ('name',)


class rejaAdmin(admin.ModelAdmin):
    list_display = ('sarlavha', 'batafsil', 'sana','bajarildi', 'student')
    list_filter = ('bajarildi', 'student__kurs')   
    search_fields = ('sarlavha', 'student__name') 
    raw_id_fields = ('student',)  

admin.site.register(Student,StudentAdmin)
admin.site.register(Reja,rejaAdmin)