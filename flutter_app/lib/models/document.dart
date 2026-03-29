class AppDocument {
  final String name;

  AppDocument({
    required this.name,
  });

  factory AppDocument.fromName(String name) {
    return AppDocument(name: name);
  }
}