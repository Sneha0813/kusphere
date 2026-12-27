import 'package:flutter/material.dart';

import '../../../core/theme/app_theme.dart';
import 'id_verify_screen.dart';
import '../../navigation/main_shell.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  final _emailController = TextEditingController();
  final _passwordController = TextEditingController();
  String? _errorText;

  bool _isCampusEmail(String email) {
    final lower = email.trim().toLowerCase();
    return lower.endsWith('@ku.edu.np') || lower.endsWith('@student.ku.edu.np');
  }

  void _handleContinue() {
    final email = _emailController.text.trim();
    if (!_isCampusEmail(email)) {
      setState(() {
        _errorText = 'Use your @ku.edu.np or @student.ku.edu.np email.';
      });
      return;
    }
    setState(() => _errorText = null);
    Navigator.of(context).push(
      MaterialPageRoute(builder: (_) => IDVerifyScreen(campusEmail: email)),
    );
  }

  @override
  void dispose() {
    _emailController.dispose();
    _passwordController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const Icon(Icons.school, size: 64, color: AppTheme.kuNavy),
              const SizedBox(height: 12),
              const Text(
                'KUsphere',
                textAlign: TextAlign.center,
                style: TextStyle(fontSize: 28, fontWeight: FontWeight.bold),
              ),
              const SizedBox(height: 4),
              const Text(
                'Verified Kathmandu University Community',
                textAlign: TextAlign.center,
                style: TextStyle(color: Colors.grey),
              ),
              const SizedBox(height: 32),
              TextField(
                controller: _emailController,
                keyboardType: TextInputType.emailAddress,
                decoration: InputDecoration(
                  labelText: 'KU Campus Email',
                  hintText: 'name@student.ku.edu.np',
                  errorText: _errorText,
                  border: const OutlineInputBorder(),
                ),
              ),
              const SizedBox(height: 16),
              TextField(
                controller: _passwordController,
                obscureText: true,
                decoration: const InputDecoration(
                  labelText: 'Password',
                  border: OutlineInputBorder(),
                ),
              ),
              const SizedBox(height: 24),
              FilledButton(
                onPressed: _handleContinue,
                child: const Text('Continue to ID Verification'),
              ),
              const SizedBox(height: 12),
              TextButton(
                onPressed: () {
                  Navigator.of(context).pushReplacement(
                    MaterialPageRoute(builder: (_) => const MainShell()),
                  );
                },
                child: const Text('Preview App Shell'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
