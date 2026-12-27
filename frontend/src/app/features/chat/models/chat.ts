export interface ChatResponse {
  response: string
}
export interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
}