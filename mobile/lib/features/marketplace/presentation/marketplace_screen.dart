import 'package:flutter/material.dart';

class MarketplaceScreen extends StatelessWidget {
  const MarketplaceScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('KU Marketplace')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: const [
          Card(
            child: ListTile(
              leading: Icon(Icons.calculate_outlined),
              title: Text('Casio fx-991EX Scientific Calculator'),
              subtitle: Text('NPR 1,800 • Like New • Verified Seller'),
              trailing: Icon(Icons.chat_bubble_outline),
            ),
          ),
        ],
      ),
    );
  }
}
