import 'dart:convert';

import 'package:http/http.dart' as http;

import '../models/message.dart';

class ApiService {
  Future<http.StreamedResponse> sendMessage({
    required String baseUrl,
    required String message,
    required String mode,
    required List<ChatMessage> history,
  }) async {
    final uri = Uri.parse('$baseUrl/chat');

    final request = http.Request('POST', uri);
    request.headers['Content-Type'] = 'application/json';

    request.body = jsonEncode({
      'message': message,
      'mode': mode,
      'history': history.map((e) => e.toJson()).toList(),
    });

    return request.send();
  }

  Future<bool> testConnection(String baseUrl) async {
    try {
      final response = await http
          .get(Uri.parse('$baseUrl/health'))
          .timeout(const Duration(seconds: 8));

      return response.statusCode == 200;
    } catch (_) {
      return false;
    }
  }
}