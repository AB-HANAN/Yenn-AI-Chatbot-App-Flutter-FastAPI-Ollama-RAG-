import 'dart:convert';

import 'package:file_picker/file_picker.dart';
import 'package:http/http.dart' as http;

import '../models/document.dart';

class DocumentService {
  Future<Map<String, dynamic>> uploadDocument({
    required String baseUrl,
    required String fileName,
    required List<int> fileBytes,
  }) async {
    final uri = Uri.parse('$baseUrl/documents/upload');

    final request = http.MultipartRequest('POST', uri);
    request.files.add(
      http.MultipartFile.fromBytes(
        'file',
        fileBytes,
        filename: fileName,
      ),
    );

    final streamedResponse = await request.send();
    final response = await http.Response.fromStream(streamedResponse);

    if (response.statusCode != 200) {
      throw Exception('Upload failed: ${response.statusCode} ${response.body}');
    }

    return jsonDecode(response.body) as Map<String, dynamic>;
  }

  Future<List<AppDocument>> fetchDocuments({
    required String baseUrl,
  }) async {
    final response = await http.get(Uri.parse('$baseUrl/documents/'));

    if (response.statusCode != 200) {
      throw Exception('Could not load documents: ${response.statusCode}');
    }

    final data = jsonDecode(response.body) as Map<String, dynamic>;
    final docs = (data['documents'] as List<dynamic>? ?? [])
        .map((e) => AppDocument.fromName(e.toString()))
        .toList();

    return docs;
  }

  Future<Map<String, dynamic>> pickAndUploadDocument({
    required String baseUrl,
  }) async {
    final result = await FilePicker.platform.pickFiles(
      withData: true,
      allowMultiple: false,
      type: FileType.custom,
      allowedExtensions: ['pdf', 'docx', 'txt'],
    );

    if (result == null || result.files.isEmpty) {
      throw Exception('No file selected.');
    }

    final file = result.files.single;
    final bytes = file.bytes;

    if (bytes == null || bytes.isEmpty) {
      throw Exception('Could not read selected file.');
    }

    return uploadDocument(
      baseUrl: baseUrl,
      fileName: file.name,
      fileBytes: bytes,
    );
  }

  Future<void> deleteDocument({
    required String baseUrl,
    required String filename,
  }) async {
    final encodedName = Uri.encodeComponent(filename);
    final response = await http.delete(
      Uri.parse('$baseUrl/documents/$encodedName'),
    );

    if (response.statusCode != 200) {
      throw Exception('Could not delete document: ${response.statusCode}');
    }
  }
}