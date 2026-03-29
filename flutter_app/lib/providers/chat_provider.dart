import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../models/message.dart';
import '../services/api_service.dart';
import '../services/document_service.dart';
import '../services/settings_service.dart';
import '../services/streaming_service.dart';

final apiServiceProvider = Provider<ApiService>((ref) => ApiService());

final streamingServiceProvider = Provider<StreamingService>(
  (ref) => StreamingService(),
);

final documentServiceProvider = Provider<DocumentService>(
  (ref) => DocumentService(),
);

final chatModeProvider = StateProvider<String>((ref) => 'auto');

final chatProvider = StateNotifierProvider<ChatNotifier, List<ChatMessage>>(
  (ref) => ChatNotifier(
    ref.read(apiServiceProvider),
    ref.read(streamingServiceProvider),
    ref.read(documentServiceProvider),
    ref,
  ),
);

class ChatNotifier extends StateNotifier<List<ChatMessage>> {
  final ApiService apiService;
  final StreamingService streamingService;
  final DocumentService documentService;
  final Ref ref;

  bool _isSending = false;

  ChatNotifier(
    this.apiService,
    this.streamingService,
    this.documentService,
    this.ref,
  ) : super([
          const ChatMessage(
            role: 'assistant',
            text:
                'Welcome to Yenn.\n\nEnter a prompt, switch modes, or upload a document to begin.',
          ),
        ]);

  void resetChat() {
    state = [
      const ChatMessage(
        role: 'assistant',
        text:
            'Welcome to Yenn.\n\nEnter a prompt, switch modes, or upload a document to begin.',
      ),
    ];
  }

  String _getBaseUrl() {
    final settingsState = ref.read(appSettingsProvider);
    final settings = settingsState.value;
    final baseUrl = settings?.backendUrl.trim() ?? '';

    if (baseUrl.isEmpty) {
      throw Exception('No backend URL is configured.');
    }

    return baseUrl;
  }

  Future<String> uploadDocument() async {
    final result = await documentService.pickAndUploadDocument(
      baseUrl: _getBaseUrl(),
    );

    return result['message']?.toString() ?? 'Document uploaded.';
  }

  Future<void> sendMessage(String text, {required String mode}) async {
    if (text.trim().isEmpty || _isSending) {
      return;
    }

    String baseUrl;

    try {
      baseUrl = _getBaseUrl();
    } catch (_) {
      state = [
        ...state,
        const ChatMessage(
          role: 'assistant',
          text: 'No backend URL is configured. Open settings and add one.',
        ),
      ];
      return;
    }

    _isSending = true;

    final userMessage = ChatMessage(role: 'user', text: text.trim());
    final historyForBackend = [...state, userMessage];

    state = [
      ...state,
      userMessage,
      const ChatMessage(role: 'assistant', text: ''),
    ];

    try {
      final response = await apiService.sendMessage(
        baseUrl: baseUrl,
        message: text.trim(),
        mode: mode,
        history: historyForBackend,
      );

      if (response.statusCode != 200) {
        final updated = [...state];
        updated[updated.length - 1] = ChatMessage(
          role: 'assistant',
          text: 'Backend error: ${response.statusCode}',
        );
        state = updated;
        return;
      }

      final tokenStream = streamingService.parseSse(response.stream);

      await for (final token in tokenStream) {
        final updated = [...state];
        final last = updated.last;

        final combinedRaw = last.text + token;
        final combinedClean = streamingService.cleanMarkdown(combinedRaw);
        final combinedVisible =
            streamingService.normalizeVisibleSpacing(combinedClean);

        updated[updated.length - 1] = last.copyWith(text: combinedVisible);
        state = updated;
      }

      if (state.isNotEmpty && state.last.text.trim().isEmpty) {
        final updated = [...state];
        updated[updated.length - 1] = const ChatMessage(
          role: 'assistant',
          text: 'No response was returned.',
        );
        state = updated;
      }
    } catch (e) {
      final updated = [...state];
      updated[updated.length - 1] = ChatMessage(
        role: 'assistant',
        text: 'Connection failed.\n\n$e',
      );
      state = updated;
    } finally {
      _isSending = false;
    }
  }
}