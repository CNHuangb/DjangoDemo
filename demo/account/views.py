from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views import View
from account.models import User

# Create your views here.

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        headers ={
            'token':'andy11111',

        }

        # return HttpResponse(f"用户名{username}的密码是{password}！",
        #                     content_type = "text/html; charset=utf-8",
        #                     status = 404,
        #                     headers=headers)
    
        res = {
            'name': username,
            'password':password,
            'status': 200,
            'message': 'OK'

        }

        return JsonResponse(res)

    elif request.method == 'GET':
        # FORBIDDEN_IP = ['127.0.0.1']
        # if request.META.get('REMOTE_ADDR') in FORBIDDEN_IP:
        #     return HttpResponse('请求异常')
        # # print(request.META.get('REMOTE_ADDR'))


        print(request.headers.get('User-Agent'))

        return render(request, 'login.html')



    # if request.POST:
    #     username = request.POST.get('username')
    #     password = request.POST.get('password')

    #     return HttpResponse(f"用户名{username}的密码是{password}！")
    # return render(request, 'login.html')


class RegisterView(View):
    def get(self, request):
        return render(request, 'register.html')

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        return HttpResponse(f"用户名{username}的密码是{password}！")
    

def adduser(request):
    username = 'Lisi'
    password = '111111'
    email = 'Lisi@outlook.com'

    # user_obj = User(username=username, password=password, email=email)
    # user_obj.save()

    # User.objects.create(username=username, password=password, email=email)


    user3 = User(username=username, password=password, email=email)
    user4 = User(username='wangwu', password='222222', email='wangwu@outlook.com')

    user_list = [user3, user4]

    User.objects.bulk_create(user_list)


    return HttpResponse(f"用户创建成功！")


def userlist(request):
    
    # users = User.objects.all()
    # for user in users:
    #     print(user.username)



    # user = User.objects.get(username='Bin')


    # user = User.objects.first()

    # user = User.objects.last()

    # users = User.objects.filter(id__gt = 1)
    
    # for user in users:
    #     print(user.username)


    user = User.objects.get(id__exact=2)
    print(user.username)
    
    return HttpResponse('查询用户')




def updateuser(request):
    
    user = User.objects.get(id=3)

    user.username = 'Lisi2'

    user.save()   
    # for user in users:
    #     print(user.username)


    # user = User.objects.get(id__exact=2)
    # print(user.username)
    
    return HttpResponse('更新用户成功')