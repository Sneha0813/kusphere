import 'package:flutter/material.dart';

class ConfessionsScreen extends StatelessWidget {
  const ConfessionsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Anonymous Confessions')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: const [
          Card(
            child: ListTile(
              leading: CircleAvatar(child: Icon(Icons.psychology)),
              title: Text('DhulikhelOwl#402'),
              subtitle: Text('Library quiet zone during finals is unmatched.'),
              trailing: Icon(Icons.flag_outlined),
            ),
          ),
        ],
      ),
    );
  }
}
