from django.urls import path
from properties import views

urlpatterns=[
    path('<int:id>/',views.property_details,name="property_details"),
    path('property',views.add_property,name="property"),
    path('edit/<int:id>/',views.edit_property,name='edit'),
    path('search',views.search,name="search"),
    path('book/<int:id>/', views.book_property, name='book'),
    path('all',views.all,name='all'),
    path('visit/<int:id>/',views.visit,name='visit'),

]