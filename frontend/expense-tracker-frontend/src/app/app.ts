import { Component, OnInit, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ExpenseService } from './services/expense.service';
import { Expense, Summary } from './models/expense.model';
import { ExpenseFormComponent } from './components/expense-form/expense-form';
import { ExpenseListComponent } from './components/expense-list/expense-list';
import { SummaryComponent } from './components/summary/summary';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule, ExpenseFormComponent, ExpenseListComponent, SummaryComponent],
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App implements OnInit {
  private expenseService = inject(ExpenseService);

  expenses: Expense[] = [];
  summary: Summary | null = null;
  editingExpense: Expense | null = null;
  filters = { category: '', date_from: '', date_to: '' };
  readonly categories = ['Comida', 'Transporte', 'Ocio', 'Salud', 'Hogar', 'Otros'];

  ngOnInit(): void {
    this.load();
  }

  load(): void {
    const active = {
      category: this.filters.category || undefined,
      date_from: this.filters.date_from || undefined,
      date_to: this.filters.date_to || undefined,
    };
    this.expenseService.getExpenses(active).subscribe(data => (this.expenses = data));
    this.expenseService.getSummary().subscribe(data => (this.summary = data));
  }

  onSaved(): void {
    this.editingExpense = null;
    this.load();
  }

  onEdit(expense: Expense): void {
    this.editingExpense = expense;
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  onDelete(id: number): void {
    if (!confirm('¿Eliminar este gasto?')) return;
    this.expenseService.deleteExpense(id).subscribe(() => this.load());
  }

  applyFilters(): void { this.load(); }

  clearFilters(): void {
    this.filters = { category: '', date_from: '', date_to: '' };
    this.load();
  }
}
