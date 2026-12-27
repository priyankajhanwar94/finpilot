
import {
  AfterViewChecked,
  Component,
  ElementRef,
  inject,
  ViewChild
} from '@angular/core';
import { FormsModule } from '@angular/forms';
import { finalize } from 'rxjs';
import { ChatService } from './services/chat.service';
import { ChatMessage } from './models/chat';

@Component({
  selector: 'app-chat',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './chat.component.html',
  styleUrl: './chat.component.scss'
})
export class ChatComponent implements AfterViewChecked {

  private chatService = inject(ChatService);

  @ViewChild('messageContainer')
  private messageContainer!: ElementRef<HTMLDivElement>;

  prompt = '';
  loading = false;
  messages: ChatMessage[] = [];

  suggestions = [
    'Show me 5 pending transactions above 5 lakh',
    'Give me a summary of transactions by status',
    'Show history for account ACC115'
  ];

  private shouldScroll = false;

  ngAfterViewChecked(): void {
    if (this.shouldScroll && this.messageContainer) {
      const element = this.messageContainer.nativeElement;
      element.scrollTop = element.scrollHeight;
      this.shouldScroll = false;
    }
  }

  sendSuggestion(suggestion: string): void {
    this.prompt = suggestion;
    this.onSend();
  }

  onSend(): void {
    const message = this.prompt.trim();

    if (!message || this.loading) {
      return;
    }

    this.messages.push({
      role: 'user',
      content: message
    });

    this.prompt = '';
    this.loading = true;
    this.shouldScroll = true;

    this.chatService.getChat(message)
      .pipe(
        finalize(() => {
          this.loading = false;
          this.shouldScroll = true;
        })
      )
      .subscribe({
        next: (res) => {
          this.messages.push({
            role: 'assistant',
            content: res.response
          });
          this.shouldScroll = true;
        },
        error: (err) => {
          console.error('Chat API error:', err);

          this.messages.push({
            role: 'assistant',
            content: 'I could not process your request. Please check the connection and try again.'
          });

          this.shouldScroll = true;
        }
      });
  }
}
