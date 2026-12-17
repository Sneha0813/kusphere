import 'package:flutter/material.dart';

class CommunitiesScreen extends StatelessWidget {
  const CommunitiesScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Department & Club Channels')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: const [
          ListTile(
            leading: Icon(Icons.code),
            title: Text('/k/docse'),
            subtitle: Text('Department of Computer Science & Engineering'),
          ),
          ListTile(
            leading: Icon(Icons.groups),
            title: Text('/k/kucc'),
            subtitle: Text('Kathmandu University Computer Club'),
          ),
        ],
      ),
    );
  }
}
