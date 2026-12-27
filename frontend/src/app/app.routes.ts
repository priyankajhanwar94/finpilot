import { Routes } from '@angular/router';

export const routes: Routes = [
    {
        path: '',
        loadComponent: () =>
            import('./features/transactions/transactions.component')
                .then(c => c.TransactionsComponent),
        children: [
            {
                path: 'chat',
                loadComponent: () =>
                    import('./features/chat/chat.component')
                        .then(c => c.ChatComponent),
                outlet: 'chat'
            }
        ]
    }
];