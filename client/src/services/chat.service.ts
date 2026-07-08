import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ChatService {
  // כתובת שרת ה-FastAPI שלך
  private apiUrl = 'http://127.0.0.1:8000/agent';

  constructor(private http: HttpClient) { }

  sendMessage(message: string): Observable<any> {
    // שליחת אובייקט JSON עם השדה message כפי שהגדרת בשרת
    return this.http.post<any>(this.apiUrl, { message: message });
  }
}