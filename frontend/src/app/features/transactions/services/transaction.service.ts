import { inject, Injectable } from '@angular/core';
import { Transaction } from '../models/transaction';
import { Observable } from 'rxjs';
import { HttpClient, HttpParams } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class TransactionService {
  private http = inject(HttpClient)

  getTransactions(filters?: {
    status?: string;
    min_amount?: number;
    payment_type?: string;
    sort_by?: string;
    sort_order?: string;
    limit?: number;
    offset?: number;
  }): Observable<Transaction[]> {
    let params = new HttpParams();

    if (filters?.status) {
      params = params.set('status', filters.status);
    }

    if (filters?.min_amount !== undefined) {
      params = params.set('min_amount', filters.min_amount);
    }

    if (filters?.payment_type) {
      params = params.set('payment_type', filters.payment_type);
    }

    if (filters?.sort_by) {
      params = params.set('sort_by', filters.sort_by);
    }

    if (filters?.sort_order) {
      params = params.set('sort_order', filters.sort_order);
    }
    if (filters?.limit !== undefined) {
      params = params.set('limit', filters.limit.toString());
    }

    if (filters?.offset !== undefined) {
      params = params.set('offset', filters.offset.toString());
    }
    return this.http.get<Transaction[]>(
      "http://127.0.0.1:8000/transactions",
      { params }
    );
  }
}
