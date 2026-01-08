from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Expense
from django.db.models import Sum
from app.excel_report import export_expenses_excel
import json

@csrf_exempt
def create_expense(request):
    if request.method == 'POST':
        try:
            try:
                data = json.loads(request.body.decode('utf-8'))
            except json.JSONDecodeError:
                return JsonResponse({"error": "Invalid JSON"}, status=400)
            
            Expense.objects.create(
                
                date = data['date'],
                category = data['category'],
                amount = data['amount'],
                description = data['description'],
                payment_mode = data['payment_mode'],
                merchant_name = data['merchant_name'],
                location = data['location'],
                notes = data.get('notes'),
                created_by = data['created_by']
                
            )
            
            return JsonResponse({'Message':'Expense is created successfully'}, status=201)
        except Expense.DoesNotExist:
            return JsonResponse({'Error': 'Expense object not found'}, status=400)
    else:
        return JsonResponse(
            {"error": "Method Not Allowed. Use POST method."},
            status=405
        )
        
@csrf_exempt
def get_all_expenses(request):
    if request.method == 'GET':
        expense = Expense.objects.all().values()
        
        return JsonResponse(list(expense), safe=False)

    else:
        return JsonResponse(
            {"error": "Method Not Allowed. Use GET method."},
            status=405
        )
    
@csrf_exempt
def get_expense_by_id(request, id):
    if request.method == "GET":
        expense = Expense.objects.filter(expense_id = id).values().first()
    
        if not expense:
            return JsonResponse({'Error':'Expenses not found'}, status=404)
        return JsonResponse(expense)
    else:
        return JsonResponse(
            {"error": "Method Not Allowed. Use GET method."},
            status=405
        )


@csrf_exempt
def update_expense(request, id):
    if request.method == "PUT":
        
        data = json.loads(request.body.decode('utf-8'))
        
        try:
            expense = Expense.objects.get(expense_id = id)
            
            expense.date = data['date']
            expense.category = data['category']
            expense.amount = data['amount']
            expense.description = data['description']
            expense.payment_mode = data['payment_mode']
            expense.merchant_name = data['merchant_name']
            expense.location = data['location']
            expense.notes = data['notes']
            expense.save()
            
            return JsonResponse({'Message':'Expense is update successfully'}, status=200)
        except Expense.DoesNotExist:
            return JsonResponse({'Error':'Expenses not found'}, status=404)
    else:
        return JsonResponse(
            {"error": "Method Not Allowed. Use PUT method."},
            status=405
        )
@csrf_exempt        
def delete_expense(request, id):
    
    if request.method == 'DELETE':
        try:
            expense = Expense.objects.get(expense_id = id).delete()
            
            return JsonResponse({"Message":'Expense deleted successfully'}, status=200)     
        except Expense.DoesNotExist:
            return JsonResponse({'Error':"Expense object not found"}, status=400)
    
    else:
        return JsonResponse(
            {"error": "Method Not Allowed. Use DELETE method."},
            status=405
        )

@csrf_exempt
def get_summery(request):
    if request.method == 'GET':
        summery = Expense.objects.values('category').annotate(total_amount = Sum('amount'))
        return JsonResponse(list(summery), safe=False)
    else:
        return JsonResponse(
            {"error": "Method Not Allowed. Use GET method."},
            status=405
        )


@csrf_exempt
def get_export_excel(request):
    if request.method == "GET":
        response = export_expenses_excel(request)
        return response

    else:
        return JsonResponse(
            {"error": "Method Not Allowed. Use GET method."},
            status=405
        )