from django.urls import path
from app1.views import learn_dajngo


urlpatterns = [
    path('dj/', learn_dajngo, {'status': 'OK'})
    
]