import 'package:flutter/material.dart';

class AppTheme {
  static const Color kBackground = Color(0xFF0B0B0F);
  static const Color kSurface = Color(0xFF16161D);
  static const Color kSurfaceSoft = Color(0xFF1E1E28);
  static const Color kAccent = Color(0xFFD11F3A);
  static const Color kAccentSoft = Color(0xFF8A1025);
  static const Color kTextPrimary = Color(0xFFF5F5F7);
  static const Color kTextSecondary = Color(0xFFBDBDC7);
  static const Color kBorder = Color(0xFF2D2D39);

  static ThemeData get darkTheme {
    return ThemeData(
      brightness: Brightness.dark,
      scaffoldBackgroundColor: kBackground,
      colorScheme: const ColorScheme.dark(
        primary: kAccent,
        secondary: kAccentSoft,
        surface: kSurface,
      ),
      appBarTheme: const AppBarTheme(
        backgroundColor: Color(0xAA0B0B0F),
        elevation: 0,
        centerTitle: false,
      ),
      inputDecorationTheme: InputDecorationTheme(
        filled: true,
        fillColor: kSurface,
        hintStyle: const TextStyle(color: kTextSecondary),
        border: OutlineInputBorder(
          borderRadius: BorderRadius.circular(18),
          borderSide: const BorderSide(color: kBorder),
        ),
        enabledBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(18),
          borderSide: const BorderSide(color: kBorder),
        ),
        focusedBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(18),
          borderSide: const BorderSide(color: kAccent),
        ),
      ),
    );
  }
}