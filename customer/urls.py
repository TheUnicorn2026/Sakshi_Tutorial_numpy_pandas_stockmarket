from django.urls import path
from .views import CustomerAPI,CustomerDelete,Customerupdate,CustomerLogin

urlpatterns=[
    path('',CustomerAPI.as_view()),
    path('<int:id>/', CustomerAPI.as_view()),

    # delete in customerDelete class
    path('',CustomerDelete.as_view()),
    path('delete/<int:id>/', CustomerDelete.as_view()),
    
    # put in customerupdate class
    path('',Customerupdate.as_view()),
    path('update/<int:id>/', Customerupdate.as_view()),
    path('login/',CustomerLogin.as_view())

]