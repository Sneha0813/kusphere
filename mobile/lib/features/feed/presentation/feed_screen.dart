import 'package:flutter/material.dart';

class FeedScreen extends StatelessWidget {
  const FeedScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('KUsphere Feed')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: const [
          Card(
            child: ListTile(
              leading: CircleAvatar(child: Text('KU')),
              title: Text('Welcome to KUsphere'),
              subtitle: Text('Verified DoCSE • Dhulikhel Central Campus'),
            ),
          ),
        ],
      ),
    );
  }
}
