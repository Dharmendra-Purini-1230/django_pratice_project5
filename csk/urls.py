from django.urls import path
from csk.views import *
app_name='dharma'
urlpatterns=[
    path('captain/',captain,name='captain'),
]