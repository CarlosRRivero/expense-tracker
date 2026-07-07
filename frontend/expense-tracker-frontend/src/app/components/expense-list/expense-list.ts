import { Component, EventEmitter, Input, Output } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Expense } from '../../models/expense.model';

@Component({
  selector: 'app-expense-list',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './expense-list.html',
  styleUrl: './expense-list.css',
})
export class ExpenseListComponent {
  @Input() expenses: Expense[] = [];
  @Output() deleted = new EventEmitter<number>();
  @Output() edited = new EventEmitter<Expense>();
}
