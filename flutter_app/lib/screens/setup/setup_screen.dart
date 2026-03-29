import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/app_theme.dart';
import '../../providers/chat_provider.dart';
import '../../services/settings_service.dart';
import '../chat/chat_screen.dart';

class SetupScreen extends ConsumerStatefulWidget {
  const SetupScreen({super.key});

  @override
  ConsumerState<SetupScreen> createState() => _SetupScreenState();
}

class _SetupScreenState extends ConsumerState<SetupScreen> {
  final TextEditingController _urlController = TextEditingController();
  bool _isTesting = false;
  String? _status;

  @override
  void dispose() {
    _urlController.dispose();
    super.dispose();
  }

  Future<void> _saveAndContinue() async {
    final url = _urlController.text.trim();

    if (url.isEmpty) {
      setState(() {
        _status = 'Please enter a backend URL.';
      });
      return;
    }

    setState(() {
      _isTesting = true;
      _status = 'Testing connection...';
    });

    final api = ref.read(apiServiceProvider);
    final ok = await api.testConnection(url);

    if (!mounted) {
      return;
    }

    if (!ok) {
      setState(() {
        _isTesting = false;
        _status = 'Could not connect to backend.';
      });
      return;
    }

    await ref.read(appSettingsProvider.notifier).updateBackendUrl(url);

    if (!mounted) {
      return;
    }

    setState(() {
      _isTesting = false;
      _status = 'Connected successfully.';
    });

    Navigator.of(context).pushReplacement(
      MaterialPageRoute(builder: (_) => const ChatScreen()),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        decoration: const BoxDecoration(
          image: DecorationImage(
            image: AssetImage('assets/images/background.jpg'),
            fit: BoxFit.cover,
          ),
        ),
        child: Container(
          color: Colors.black.withValues(alpha: 0.72),
          child: Center(
            child: SingleChildScrollView(
              padding: const EdgeInsets.all(24),
              child: Container(
                width: 460,
                padding: const EdgeInsets.all(24),
                decoration: BoxDecoration(
                  color: AppTheme.kSurface.withValues(alpha: 0.92),
                  borderRadius: BorderRadius.circular(24),
                  border: Border.all(color: AppTheme.kBorder),
                  boxShadow: const [
                    BoxShadow(
                      color: Colors.black54,
                      blurRadius: 20,
                      offset: Offset(0, 10),
                    ),
                  ],
                ),
                child: Column(
                  children: [
                    Image.asset(
                      'assets/images/logo.png',
                      height: 88,
                    ),
                    const SizedBox(height: 16),
                    const Text(
                      'Yenn',
                      style: TextStyle(
                        fontSize: 30,
                        fontWeight: FontWeight.w700,
                      ),
                    ),
                    const SizedBox(height: 8),
                    const Text(
                      'Enter your backend URL to talk to Yenn.',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        color: AppTheme.kTextSecondary,
                        fontSize: 15,
                      ),
                    ),
                    const SizedBox(height: 24),
                    TextField(
                      controller: _urlController,
                      decoration: const InputDecoration(
                        labelText: 'Backend URL',
                        hintText:
                            'https://your-cloudflare-url.trycloudflare.com',
                      ),
                    ),
                    const SizedBox(height: 16),
                    SizedBox(
                      width: double.infinity,
                      height: 52,
                      child: ElevatedButton(
                        onPressed: _isTesting ? null : _saveAndContinue,
                        style: ElevatedButton.styleFrom(
                          backgroundColor: AppTheme.kAccent,
                          shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(16),
                          ),
                        ),
                        child: Text(
                          _isTesting ? 'Connecting...' : 'Connect',
                          style: const TextStyle(
                            color: Colors.white,
                            fontSize: 16,
                          ),
                        ),
                      ),
                    ),
                    if (_status != null) ...[
                      const SizedBox(height: 14),
                      Text(
                        _status!,
                        textAlign: TextAlign.center,
                        style: const TextStyle(color: AppTheme.kTextSecondary),
                      ),
                    ],
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}