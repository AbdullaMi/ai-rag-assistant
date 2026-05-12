import { Component } from '@angular/core';
import { ApiService } from '../../services/api.service';

interface ChatMessage {
  type: 'user' | 'assistant';
  content: string;
}

@Component({
  selector: 'app-chat',
  templateUrl: './chat.component.html',
  styleUrls: ['./chat.component.css']
})
export class ChatComponent {
  question = '';
  messages: ChatMessage[] = [];
  loading = false;

  constructor(private apiService: ApiService) { }

  sendMessage(): void {
    if (!this.question.trim()) {
      return;
    }

    const userMessage = this.question;
    this.messages.push({
      type: 'user',
      content: userMessage
    });

    this.question = '';
    this.loading = true;

    this.apiService.chat(userMessage).subscribe({
      next: (response) => {
        this.loading = false;
        this.messages.push({
          type: 'assistant',
          content: response.answer
        });
      },
      error: (error) => {
        this.loading = false;
        this.messages.push({
          type: 'assistant',
          content: `Error: ${error.error?.detail || error.message || 'Failed to get response'}`
        });
      }
    });
  }

  onKeyPress(event: KeyboardEvent): void {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      this.sendMessage();
    }
  }
}
