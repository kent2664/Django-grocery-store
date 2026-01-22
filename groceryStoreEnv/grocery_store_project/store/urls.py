# store/urls.py
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views # import auth views for password change

urlpatterns = [
    path('products/', views.product_list, name='product_list'),
    path('products/add/', views.add_product, name='add_product'),
    path('products/update/<int:pk>/', views.update_product, name='update_product'),
    path('basket/add/<int:product_id>/', views.add_to_basket, name='add_to_basket'),
    path('basket/', views.view_basket, name='view_basket'),
    path('my-orders/', views.my_orders, name='my_orders'),
    path('manage-orders/', views.manage_baskets, name='manage_baskets'),
    path('customers/', views.customer_list, name='customer_list'),
    path('customers/<int:user_id>/history/', views.customer_history, name='customer_history'),
    path('basket/status/<int:basket_id>/<str:status>/', views.change_basket_status, name='change_basket_status'),
    path('customers/<int:user_id>/history/', views.customer_history, name='customer_history'),
    path('password-change/', 
         auth_views.PasswordChangeView.as_view(template_name='store/password_change.html'),  #password change view
         name='password_change'),
    path('password-change/done/', 
         auth_views.PasswordChangeDoneView.as_view(template_name='store/password_change_done.html'), #password change done view
         name='password_change_done'),
]