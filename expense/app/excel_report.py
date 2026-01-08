from openpyxl import Workbook
from django.http import JsonResponse, HttpResponse
from .models import Expense

def export_expenses_excel(request):
    
    wb = Workbook()
    ws = wb.active
    ws.title = "Expenses"
    
    headers = [ 
               "Expense ID", "Date", "Category", "Amount", "Description",
               "Payment Mode", "Mechant Name", "Location", "Notes", "Created By"
               ]
    
    ws.append(headers)
    
    for exp in Expense.objects.all():
        ws.append([
            exp.expense_id, exp.date, exp.category, exp.amount, exp.description, 
            exp.payment_mode, exp.merchant_name, exp.location, exp.notes, exp.created_by
            ])
        
    response = HttpResponse(content_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response["Content-Disposition"] = 'attachment: filename = "expeses.xlsx"'
    wb.save(response)
    return response 