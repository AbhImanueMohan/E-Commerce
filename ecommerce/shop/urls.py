from django.urls import path 
from django.contrib.auth import views as auth_views
from . import views 
urlpatterns = [
     path('', views.product_list, name='product_list'),
    path('cart/', views.cart_detail, name='cart_detail'),
      path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
        path('checkout/', views.checkout, name='checkout'),
          path('signup/', views.signup, name='signup'),
            # signup page 
            path('remove-item/<int:item_id>/', views.remove_order_item, name='remove_order_item'),
              # Auth URLs 
            path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
              path('login/', auth_views.LoginView.as_view(template_name='shop/login.html'), name='login'),
               path('remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
 ]
