
from django.urls import path
from . import views


# localhost:8000/departments
# local host:8000/department/admission
urlpatterns = [
    path('', views.all_departments, name='all_departments'),
    path('<int:dep_id>/', views.dep_detail, name='dep_detail'),
    path('college/', views.college_form_view, name='college_form_view'),
    # path('admission/', views.admission, name='admission'),


]
