from django.db import models
from utils.basemodels import BaseModel

# Create your models here.

class User(BaseModel):
    id = models.AutoField(primary_key=True)
    username = models.CharField(verbose_name='用户名', max_length=30, null=True, blank=True, unique=True)
    password = models.CharField(verbose_name='密码', max_length=30)
    email = models.EmailField(verbose_name='邮箱', null=True, blank=True, unique=True)

    class Meta:
        db_table = 'user'
        verbose_name = '用户信息'
        verbose_name_plural = '用户信息'

    def __str__(self):
        return self.username