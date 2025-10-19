from django.urls import path,include
from.import views

app_name='item'

urlpatterns=[
    path('',views.items,name='items'),
    path('new/',views.New,name='new'),
    path('<int:pk>/',views.detail,name='detail'),
    path('<int:pk>/delete/',views.delete,name='delete'),
    path('<int:pk>/edit/',views.Edit,name='edit'),
]