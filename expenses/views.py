from django.db.models import Sum
from gc import get_objects

from django.shortcuts import get_object_or_404, render, redirect

from .models import Expense
from .forms import ExpenseForm

def index(request):
    expenses = Expense.objects.all()
    total = expenses.aggregate(total = Sum('amount'))['total'] or 0
    return render(request, 'expenses/index.html', 
                  {'expenses' : expenses, 'total' : total })

def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)

        if form.is_valid():
            form.save()    
            return redirect( 'expenses:index')
    else:
        form = ExpenseForm()
    return render( request, 'expenses/add_expense.html', {'form' : form} )

def edit_expense(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id)

    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense )

        if form.is_valid():
            form.save()
            return redirect( 'expenses:index' )
    else:
        form = ExpenseForm(instance=expense)
            
    return render(request, 'expenses/edit_expense.html', {'form' : form})

def delete_expense(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id)

    if request.method == 'POST':
        expense.delete()
        return redirect( 'expenses:index' )

    return render(request, 'expenses/delete_expense.html', {'expense' : expense})