from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.home, name='home'), 
    # path('evenodd/<int:number>/', views.even_odd, name='evenodd'),
    # re_path(
    #     r'^user123/(?P<email>[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})/$',
    #     views.user_by_email,
    #     name="user_by_email"
    # ),
    path('mo/',views.index),
    path('resume/',views.resume),
    path('fruits/',views.fruits_list)

]