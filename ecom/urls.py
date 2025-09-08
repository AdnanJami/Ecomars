from django.urls import path
from ecom import views
urlpatterns = [  
    path('', view=views.home, name='home'),
    path('<int:pk>/', view=views.product, name='product'),

]