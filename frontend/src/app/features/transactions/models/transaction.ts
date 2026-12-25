export interface Transaction{
    id: number,
    transaction_id: string,
    account_id: string,
    amount: number,
    currency: string,
    status:	string,
    payment_type: string,
    created_at: string
}

export interface TransactionFilters {
    status?: string;
    min_amount?: number;
    payment_type?: string;
    sort_by?: string;
    sort_order?: string;
    limit?: number;
    offset?: number;
}