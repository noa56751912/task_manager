import { Component } from '@angular/core';
import { ChatService } from '../../services/chat.service';
import { CommonModule } from '@angular/common'; // הוספנו את זה
import { FormsModule } from '@angular/forms'; // הוספנו את זה
interface Message {
  text: string;
  sender: 'user' | 'bot';
}

@Component({
  selector: 'app-chat',
  templateUrl: './chat.html',
  standalone: true,
  imports: [CommonModule, FormsModule], // הוספנו את זה
  styleUrls: ['./chat.scss']
})
export class ChatComponent {
  messages: Message[] = [
    { text: 'שלום! איך אפשר לעזור לך עם המשימות היום?', sender: 'bot' }
  ];
  userInput: string = '';
  isLoading: boolean = false;

  constructor(private chatService: ChatService) {}

  sendMessage() {
    if (!this.userInput.trim()) return;

    const userText = this.userInput;
    // 1. הוספת הודעת המשתמש למסך
    this.messages.push({ text: userText, sender: 'user' });
    this.userInput = '';
    this.isLoading = true;

    // 2. קריאה לשרת באמצעות ה-Service
    this.chatService.sendMessage(userText).subscribe({
      next: (res) => {
        // המרת התשובה למחרוזת במידת הצורך והצגתה
        const botReply = typeof res === 'string' ? res : res.response;
        this.messages.push({ text: botReply, sender: 'bot' });
        this.isLoading = false;
      },
      error: (err) => {
        console.error('Error:', err);
        this.messages.push({ text: 'אופס, משהו השתבש בתקשורת עם השרת. ודאי ש-uvicorn רץ.', sender: 'bot' });
        this.isLoading = false;
      }
    });
  }
}