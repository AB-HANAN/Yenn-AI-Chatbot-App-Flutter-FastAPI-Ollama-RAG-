import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:shared_preferences/shared_preferences.dart';

class AppSettings {
  final String backendUrl;

  const AppSettings({
    required this.backendUrl,
  });

  AppSettings copyWith({
    String? backendUrl,
  }) {
    return AppSettings(
      backendUrl: backendUrl ?? this.backendUrl,
    );
  }
}

class SettingsService {
  static const String backendUrlKey = 'backend_url';

  Future<AppSettings> loadSettings() async {
    final prefs = await SharedPreferences.getInstance();

    return AppSettings(
      backendUrl: prefs.getString(backendUrlKey) ?? '',
    );
  }

  Future<void> saveBackendUrl(String url) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(backendUrlKey, url.trim());
  }

  Future<void> clearBackendUrl() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove(backendUrlKey);
  }
}

final settingsServiceProvider = Provider<SettingsService>(
  (ref) => SettingsService(),
);

final appSettingsProvider =
    StateNotifierProvider<AppSettingsNotifier, AsyncValue<AppSettings>>(
  (ref) => AppSettingsNotifier(ref.read(settingsServiceProvider)),
);

class AppSettingsNotifier extends StateNotifier<AsyncValue<AppSettings>> {
  final SettingsService settingsService;

  AppSettingsNotifier(this.settingsService)
      : super(const AsyncValue.loading()) {
    load();
  }

  Future<void> load() async {
    try {
      final settings = await settingsService.loadSettings();
      state = AsyncValue.data(settings);
    } catch (e, st) {
      state = AsyncValue.error(e, st);
    }
  }

  Future<void> updateBackendUrl(String url) async {
    await settingsService.saveBackendUrl(url);
    await load();
  }

  Future<void> clearBackendUrl() async {
    await settingsService.clearBackendUrl();
    await load();
  }
}