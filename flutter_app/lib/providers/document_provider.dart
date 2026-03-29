import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../models/document.dart';
import '../services/document_service.dart';
import '../services/settings_service.dart';

final documentServiceProvider = Provider<DocumentService>(
  (ref) => DocumentService(),
);

final documentProvider =
    StateNotifierProvider<DocumentNotifier, AsyncValue<List<AppDocument>>>(
  (ref) => DocumentNotifier(ref.read(documentServiceProvider), ref),
);

class DocumentNotifier extends StateNotifier<AsyncValue<List<AppDocument>>> {
  final DocumentService documentService;
  final Ref ref;

  DocumentNotifier(this.documentService, this.ref)
      : super(const AsyncValue.loading()) {
    loadDocuments();
  }

  String _getBaseUrl() {
    final settings = ref.read(appSettingsProvider).value;
    final baseUrl = settings?.backendUrl.trim() ?? '';

    if (baseUrl.isEmpty) {
      throw Exception('No backend URL is configured.');
    }

    return baseUrl;
  }

  Future<void> loadDocuments() async {
    try {
      state = const AsyncValue.loading();
      final docs = await documentService.fetchDocuments(
        baseUrl: _getBaseUrl(),
      );
      state = AsyncValue.data(docs);
    } catch (e, st) {
      state = AsyncValue.error(e, st);
    }
  }

  Future<String> uploadDocument() async {
    try {
      final result = await documentService.pickAndUploadDocument(
        baseUrl: _getBaseUrl(),
      );
      await loadDocuments();
      return result['message']?.toString() ?? 'Document uploaded.';
    } catch (e, st) {
      state = AsyncValue.error(e, st);
      rethrow;
    }
  }

  Future<void> deleteDocument(String filename) async {
    try {
      await documentService.deleteDocument(
        baseUrl: _getBaseUrl(),
        filename: filename,
      );
      await loadDocuments();
    } catch (e, st) {
      state = AsyncValue.error(e, st);
      rethrow;
    }
  }
}