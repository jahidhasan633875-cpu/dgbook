from django.urls import path
from . import views

urlpatterns = [

     
    path('register/',views.registerPage,name='register'),
    
    path('',views.loginPage,name='login'),
  
    path('book/', views.book_view, name='book'),
    path('book/delete/<int:id>/', views.book_delete, name='book_delete'),
    path('book/update/<int:id>/', views.book_update, name='book_update'),

    path('library/', views.library_view, name='library'),
    path('library/delete/<int:id>/', views.library_delete, name='library_delete'),
    path('library/update/<int:id>/', views.library_update, name='library_update'),
]