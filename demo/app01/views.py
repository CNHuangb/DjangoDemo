from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
from app01.models import Article
from account.models import User
from datetime import datetime

# Create your views here.


def helloworld(request):
    return HttpResponse('Hello World!')


def article_year(request,year):
    return HttpResponse(f'Article Year {year}!')


def article_month(request, year, month):
    return HttpResponse(f'Article Year {year} and {month}!')



def article_flag(request, year, month, flag):
    return HttpResponse(f'Article Year {year} and {month} and {flag}!')


def get_current_datetime(request):
    today = datetime.today()
    format_today = today.strftime("%Y-%m-%d")
    html = f"<h1>今天是{format_today}</h1>"
    return HttpResponse(html)


def list(request):
    author = 'bin'
    article_number = 20

    # article_list = []

    article_list = [
        '第一篇文章：Python','第二篇文章','第三篇文章'
    ]

    info = {
        'name':'bin',
        'age':'46',
        'program_language':['python','java','C'],
    }

    content = """
        <ul>
        <li class="row1">第三篇文章</li>
        3
        </ul>

    """

    return render(request,'list.html',{'author':author, 'article_number':article_number, 'article_list':article_list, 'info':info, 'content':content})


def addarticle(request):

    uer_obj = User.objects.first();

    article1 = Article(title = 'first article', content = '第一篇文章', publish_date = datetime.now(), user = uer_obj)

    article1.save()


    return HttpResponse('创建文章成功!')