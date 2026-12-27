import 'package:flutter/material.dart';

import '../../../core/theme/app_theme.dart';
import '../../navigation/main_shell.dart';

class IDVerifyScreen extends StatefulWidget {
  final String campusEmail;

  const IDVerifyScreen({super.key, required this.campusEmail});

  @override
  State<IDVerifyScreen> createState() => _IDVerifyScreenState();
}

class _IDVerifyScreenState extends State<IDVerifyScreen> {
  bool _isScanning = false;
  bool _isVerified = false;

  Future<void> _simulateOnDeviceOCR() async {
    setState(() => _isScanning = true);
    await Future.delayed(const Duration(seconds: 1));
    if (!mounted) return;
    setState(() {
      _isScanning = false;
      _isVerified = true;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Student ID Verification')),
      body: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              'Campus Email: ${widget.campusEmail}',
              style: const TextStyle(fontWeight: FontWeight.w600),
            ),
            const SizedBox(height: 16),
            Container(
              height: 200,
              decoration: BoxDecoration(
                border: Border.all(color: Colors.grey.shade400),
                borderRadius: BorderRadius.circular(12),
              ),
              child: Center(
                child: _isScanning
                    ? const CircularProgressIndicator()
                    : Column(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          Icon(
                            _isVerified ? Icons.verified : Icons.badge_outlined,
                            size: 56,
                            color: _isVerified ? AppTheme.verifiedBlue : AppTheme.kuNavy,
                          ),
                          const SizedBox(height: 8),
                          Text(
                            _isVerified
                                ? 'ID Matched — Verified KU Student'
                                : 'Scan Physical KU Student ID Card\n(Google ML Kit On-Device OCR)',
                            textAlign: TextAlign.center,
                          ),
                        ],
                      ),
              ),
            ),
            const SizedBox(height: 24),
            FilledButton.icon(
              onPressed: _isScanning ? null : _simulateOnDeviceOCR,
              icon: const Icon(Icons.camera_alt),
              label: const Text('Scan KU ID Card'),
            ),
            const SizedBox(height: 12),
            if (_isVerified)
              OutlinedButton(
                onPressed: () {
                  Navigator.of(context).pushAndRemoveUntil(
                    MaterialPageRoute(builder: (_) => const MainShell()),
                    (_) => false,
                  );
                },
                child: const Text('Enter KUsphere'),
              ),
          ],
        ),
      ),
    );
  }
}
