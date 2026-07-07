import { Component, EventEmitter, Input, OnChanges, Output, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { ExpenseService } from '../../services/expense.service';
import { Expense, ExpenseCreate } from '../../models/expense.model';

@Component({
  selector: 'app-expense-form',
  standalone: true,
  imports: [FormsModule, CommonModule],
  templateUrl: './expense-form.html',
  styleUrl: './expense-form.css',
})
export class ExpenseFormComponent implements OnChanges {
  @Input() editingExpense: Expense | null = null;
  @Output() saved = new EventEmitter<void>();

  private expenseService = inject(ExpenseService);

  form: ExpenseCreate = { amount: 0, category: '', description: '', date: '' };
  submitting = false;
  error = '';

  readonly categories = ['Comida', 'Transporte', 'Ocio', 'Salud', 'Hogar', 'Otros'];

  ngOnChanges(): void {
    if (this.editingExpense) {
      this.form = {
        amount: this.editingExpense.amount,
        category: this.editingExpense.category,
        description: this.editingExpense.description,
        date: this.editingExpense.date,
      };
    } else {
      this.reset();
    }
  }

  submit(): void {
    this.error = '';
    this.submitting = true;
    const request$ = this.editingExpense
      ? this.expenseService.updateExpense(this.editingExpense.id, this.form)
      : this.expenseService.createExpense(this.form);

    request$.subscribe({
      next: () => {
        this.reset();
        this.saved.emit();
        this.submitting = false;
      },
      error: (err) => {
        this.error = err?.error?.detail ?? 'Error al guardar el gasto.';
        this.submitting = false;
      },
    });
  }

  cancel(): void {
    this.reset();
    this.saved.emit();
  }

  private reset(): void {
    this.form = { amount: 0, category: '', description: '', date: '' };
  }
}
