from django.urls import path
from .views import  create_expense, get_all_expenses, get_expense_by_id, update_expense, delete_expense, get_summery, get_export_excel
urlpatterns = [
    path('expenses/create/', create_expense),
    path('expenses/', get_all_expenses),
    path('expenses/<int:id>/', get_expense_by_id),
    path('expenses/update/<int:id>/', update_expense),
    path('expenses/delete/<int:id>/', delete_expense),
    path('expenses/summery/', get_summery),
    path('expenses/exportexcel/', get_export_excel),
]