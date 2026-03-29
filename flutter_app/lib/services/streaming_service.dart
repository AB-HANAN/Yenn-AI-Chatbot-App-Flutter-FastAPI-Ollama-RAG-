import 'dart:convert';

class StreamingService {
  Stream<String> parseSse(Stream<List<int>> stream) async* {
    final lines = stream.transform(utf8.decoder).transform(const LineSplitter());

    await for (final line in lines) {
      if (!line.startsWith('data: ')) {
        continue;
      }

      final value = line.substring(6);

      if (value.trim().isEmpty) {
        continue;
      }

      if (value.trim() == '[DONE]') {
        break;
      }

      yield value;
    }
  }

  String cleanMarkdown(String text) {
    return text
        .replaceAll('\r', '')
        .replaceAll('[DONE]', '')
        .replaceAllMapped(RegExp(r'\n{3,}'), (_) => '\n\n')
        .trimRight();
  }

  String normalizeVisibleSpacing(String text) {
    return text;
  }
}