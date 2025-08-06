from django.contrib import admin
from app01.models import Article

# Register your models here.


def get_author(obj):
    return obj.user.username




class ArticleAdmin(admin.ModelAdmin):
    # 显示列表
    list_display = ('id', get_author ,'title','content')
    list_display_links = ('id','title','content')
    # 过滤
    list_filter = ('title','content')
    # 搜索
    search_fields = ('title',)

    # 只读属性
    readonly_fields = ('id',)

    # 可以修改
    # list_editable = ('title','content')


get_author.short_description = '作者'


admin.site.register(Article, ArticleAdmin)