export interface Expense {
  id: number;
  amount: number;
  category: string;
  description: string;
  date: string;
}

export interface ExpenseCreate {
  amount: number;
  category: string;
  description: string;
  date: string;
}

export interface CategorySummary {
  category: string;
  total: number;
}

export interface Summary {
  total: number;
  by_category: CategorySummary[];
}
