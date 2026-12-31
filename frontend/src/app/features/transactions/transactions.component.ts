import { CommonModule } from '@angular/common';
import { Component, inject, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterModule } from '@angular/router';
import { AuthService } from '../../core/services/auth.service';
import { Transaction, TransactionFilters } from './models/transaction';
import { TransactionService } from './services/transaction.service';

@Component({
  selector: 'app-transactions',
  imports: [CommonModule, FormsModule, RouterModule],
  standalone: true,
  templateUrl: './transactions.component.html',
  styleUrl: './transactions.component.scss'
})
export class TransactionsComponent implements OnInit {
  transactionService = inject(TransactionService)
  private authService = inject(AuthService);
  private router = inject(Router);

  transactions: Transaction[] = []
  selectedStatus: string = '';
  selectedPaymentType: string = '';
  minAmount: number | null = null;
  loading: boolean = false;
  sortBy = 'created_at';
  sortOrder = 'desc';
  pageSize = 20;
  currentPage = 1;

  onStatusChange(status: string) {
    this.selectedStatus = status;
  }

  onPaymentTypeChange(paymentType: string) {
    this.selectedPaymentType = paymentType;
  }

  onMinAmountChange(minAmount: number | null) {
    this.minAmount = minAmount;
  }

  onSortChange(sortBy: string) {
    this.sortBy = sortBy;
    this.currentPage = 1; // Reset to first page when sorting changes
    this.fetchTransactions();
  }
  onSortOrderChange(sortOrder: string) {
    this.sortOrder = sortOrder;
    this.currentPage = 1; // Reset to first page when sort order changes
    this.fetchTransactions();
  }

  nextPage() {
    this.currentPage++;
    this.fetchTransactions();
  }

  previousPage() {
    if (this.currentPage > 1) {
      this.currentPage--;
      this.fetchTransactions();
    }
  }

  onApplyFilters() {
    this.currentPage = 1; // Reset to first page when filters are applied
    this.fetchTransactions();
  }

  onPageSizeChange(size: number) {
    this.pageSize = size;
    this.currentPage = 1;
    this.fetchTransactions();
  }

  fetchTransactions() {
    const filters: TransactionFilters = {};

    if (this.selectedStatus) {
      filters.status = this.selectedStatus;
    }

    if (this.selectedPaymentType) {
      filters.payment_type = this.selectedPaymentType;
    }

    if (this.minAmount !== null) {
      filters.min_amount = this.minAmount;
    }
    filters['sort_by'] = this.sortBy;
    filters['sort_order'] = this.sortOrder;
    filters['limit'] = this.pageSize;
    filters['offset'] = (this.currentPage - 1) * this.pageSize;

    this.getTransactions(filters);
  }

  ngOnInit(): void {
    const filters: TransactionFilters = {};
    this.getTransactions(filters);
  }

  getTransactions(filters?: TransactionFilters): void {
    this.loading = true;
    this.transactionService.getTransactions(filters).subscribe({
      next: (res) => {
        this.transactions = res
        this.loading = false;
      },
      error: (err) => {
        this.loading = false;
        console.error('Failed to load transactions', err);
      }
    })
  }

  logout(): void {
    this.authService.logout();
    this.router.navigate(['/login']);
  }
}
