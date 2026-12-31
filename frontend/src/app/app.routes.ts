import { Routes } from '@angular/router';
import { authGuard } from './core/guards/auth.guard';

export const routes: Routes = [
  {
    path: 'login',
    loadComponent: () =>
      import('./features/login/login.component')
        .then(c => c.LoginComponent)
  },
  {
    path: '',
    redirectTo: 'login',
    pathMatch: 'full'
  },
  {
    path: 'transactions',
    canActivate: [authGuard],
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