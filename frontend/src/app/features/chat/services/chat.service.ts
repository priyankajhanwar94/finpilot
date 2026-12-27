import { HttpClient } from '@angular/common/http';
import { inject, Injectable } from '@angular/core';
import { ChatResponse } from '../models/chat';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ChatService {
  private http = inject(HttpClient)

    getChat(message: string): Observable<ChatResponse> {
      return this.http.post<ChatResponse>("http://127.0.0.1:8000/chat",{message: message});
    }
}