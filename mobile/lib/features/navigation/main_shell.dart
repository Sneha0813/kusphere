import 'package:flutter/material.dart';

import '../../feed/presentation/feed_screen.dart';
import '../../communities/presentation/communities_screen.dart';
import '../../confessions/presentation/confessions_screen.dart';
import '../../marketplace/presentation/marketplace_screen.dart';

class MainShell extends StatefulWidget {
  const MainShell({super.key});

  @override
  State<MainShell> createState() => _MainShellState();
}

class _MainShellState extends State<MainShell> {
  int _currentIndex = 0;

  static const _screens = [
    FeedScreen(),
    CommunitiesScreen(),
    ConfessionsScreen(),
    MarketplaceScreen(),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: _screens[_currentIndex],
      bottomNavigationBar: NavigationBar(
        selectedIndex: _currentIndex,
        onDestinationSelected: (idx) => setState(() => _currentIndex = idx),
        destinations: const [
          NavigationDestination(icon: Icon(Icons.home_outlined), label: 'Feed'),
          NavigationDestination(icon: Icon(Icons.forum_outlined), label: 'Channels'),
          NavigationDestination(icon: Icon(Icons.visibility_off_outlined), label: 'Confess'),
          NavigationDestination(icon: Icon(Icons.storefront_outlined), label: 'Market'),
        ],
      ),
    );
  }
}
