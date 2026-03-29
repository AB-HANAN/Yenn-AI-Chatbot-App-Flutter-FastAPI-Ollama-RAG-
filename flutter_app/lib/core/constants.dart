import 'package:flutter_dotenv/flutter_dotenv.dart';

class AppConstants {
  static String get backendUrl =>
      dotenv.env['BACKEND_URL'] ?? 'http://127.0.0.1:8000';
}