from django.urls import path
from .views import (
    home_dashboard, filter_services, view_service_info, mechanic_work_list,
    show_mechanic_card, new_category, new_mechanic, new_service,
    edit_category_info, edit_mechanic_info, edit_service_info,
    remove_category, remove_mechanic, remove_service
)

urlpatterns = [
    path('', home_dashboard, name="main_home"),
    path('bolimlar/<int:category_id>/', filter_services, name='services_filter'),
    path('xizmatlar/info/<int:pk>/', view_service_info, name='service_item'),
    path('ustalar-ishlari/<int:mechanic_id>/', mechanic_work_list, name='mech_works'),
    path('usta-profili/<int:pk>/', show_mechanic_card, name='mech_profile'),

    path('kategoriya/yaratish/', new_category, name='cat_create'),
    path('usta/qoshish/', new_mechanic, name='mech_create'),
    path('xizmat/qoshish/', new_service, name='ser_create'),

    path('kategoriya/tahrirlash/<int:pk>/', edit_category_info, name='cat_edit'),
    path('usta/tahrirlash/<int:pk>/', edit_mechanic_info, name='mech_edit'),
    path('xizmat/tahrirlash/<int:pk>/', edit_service_info, name='ser_edit'),

    path('kategoriya/o-chirish/<int:pk>/', remove_category, name='cat_del'),
    path('usta/o-chirish/<int:pk>/', remove_mechanic, name='mech_del'),
    path('xizmat/o-chirish/<int:pk>/', remove_service, name='ser_del'),
]