from django import forms

from .models import Expense


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['description', 'amount']

        widgets = {
            'description': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'amount': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                }
            ),
            'expense_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                }
            )
        }

    def clean_amount(self):
        amount = self.cleaned_data['amount']

        if amount <= 0:
            raise forms.ValidationError(
                'The amount must be greater than zero.'
            )

        return amount