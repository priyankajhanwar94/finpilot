import { HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { LoginResponse } from '../../models/auth';

@Injectable({
  providedIn: 'root'
})
export class AuthService {
  private http = inject(HttpClient)
  sessionStorage = window.sessionStorage
    
    login(email:string, password:string): Observable<LoginResponse>{
        return this.http.post<LoginResponse>("http://127.0.0.1:8000/auth/login",{"email":email,"password":password})
    }
    getToken(){
        const token  = this.sessionStorage.getItem("token")
        return token
    }

    isLoggedIn(): boolean {
        return !!this.getToken();
    }

    logout(){
        this.sessionStorage.removeItem("token")
    }

    saveToken(token: string): void {
        this.sessionStorage.setItem('token', token);
    }
}