from django.urls import path
from bookings import views

urlpatterns = [
    path('<int:id>/',views.bookhouse,name="bookhouse"),
    path('booksuccess/<int:id>/',views.book_success,name="booksuccess"),
    path('bookadv/<int:id>/', views.book_adv, name='bookadv'),
    path('bookhouse/',views.bookhouse,name='bookhouse'),
    path('agreement/<int:id>/',views.agreement,name='agreement')

]