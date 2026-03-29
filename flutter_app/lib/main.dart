import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'core/app_theme.dart';
import 'screens/chat/chat_screen.dart';
import 'screens/setup/setup_screen.dart';
import 'services/settings_service.dart';

void main() {
  runApp(const ProviderScope(child: MyApp()));
}

class MyApp extends ConsumerWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final settingsAsync = ref.watch(appSettingsProvider);

    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Yenn',
      theme: AppTheme.darkTheme,
      home: settingsAsync.when(
        data: (settings) {
          if (settings.backendUrl.trim().isEmpty) {
            return const SetupScreen();
          }
          return const ChatScreen();
        },
        loading: () => const Scaffold(
          body: Center(child: CircularProgressIndicator()),
        ),
        error: (_, __) => const SetupScreen(),
      ),
    );
  }
}