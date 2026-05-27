from django.urls import path
from .views import *
urlpatterns = [
    path('addproduct/',add_product),
    path('viewallproducts/',veiw_all_products),
    path('delete_by_id/<int:id>',del_by_id),
    path('addtocart/<int:id>',addtocart),
    path('viewcart/',viewcart),
    path('removefromcart/<int:id>',removefromcart),
]