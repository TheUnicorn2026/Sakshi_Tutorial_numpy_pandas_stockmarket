from django.urls import path
from .views import UserAPI,UserDelete,Userupdate,UserLogin

urlpatterns=[
    path('',UserAPI.as_view()),
    path('<int:id>/', UserAPI.as_view()),

    # delete in customerDelete class
    path('',UserDelete.as_view()),
    path('delete/<int:id>/', UserDelete.as_view()),
    
    # put in customerupdate class
    path('',Userupdate.as_view()),
    path('update/<int:id>/', Userupdate.as_view()),
    path('login/',UserLogin.as_view())

]