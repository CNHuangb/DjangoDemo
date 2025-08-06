from django.contrib import admin
from account.models import User

# Register your models here.


class UserAdmin(admin.ModelAdmin):
    # 显示列表
    list_display = ('username','email')
    # 过滤
    list_filter = ('username','email')
    # 搜索
    search_fields = ('username','email')


admin.site.register(User, UserAdmin)