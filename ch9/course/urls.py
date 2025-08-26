from django.urls import path
from course.views import learn_sql, learn_fastapi

urlpatterns = [
    path('sql', learn_sql),
    path('fastapi', learn_fastapi),
]