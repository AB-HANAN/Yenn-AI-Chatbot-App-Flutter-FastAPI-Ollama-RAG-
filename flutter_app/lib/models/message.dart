class ChatMessage {
  final String role;
  final String text;

  const ChatMessage({
    required this.role,
    required this.text,
  });

  ChatMessage copyWith({
    String? role,
    String? text,
  }) {
    return ChatMessage(
      role: role ?? this.role,
      text: text ?? this.text,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'role': role,
      'text': text,
    };
  }
}