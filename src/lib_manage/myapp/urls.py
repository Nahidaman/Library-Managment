from django.urls import path

from myapp import views

urlpatterns = [
    path('form/', views.bookview, name='form'),
    path('',views.log_in, name='log_in'),
    path('sign_up/', views.sign_up, name='sign_up'),
    path('create_book/', views.create_book, name='create_book'),
    path('list_book/', views.list_book, name='list_book'),
    path('update_book/<int:pk>', views.update_book, name='update_book'),
    path('delete_book/<int:pk>', views.delete_book, name='delete_book'),

]
