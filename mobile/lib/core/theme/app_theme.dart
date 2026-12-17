import 'package:flutter/material.dart';

class AppTheme {
  static const Color kuNavy = Color(0xFF003366);
  static const Color kuCrimson = Color(0xFFA51C30);
  static const Color verifiedBlue = Color(0xFF1DA1F2);

  static ThemeData get lightTheme => ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: kuNavy,
          primary: kuNavy,
          secondary: kuCrimson,
          brightness: Brightness.light,
        ),
        appBarTheme: const AppBarTheme(
          backgroundColor: kuNavy,
          foregroundColor: Colors.white,
          elevation: 0,
        ),
      );

  static ThemeData get darkTheme => ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: kuNavy,
          primary: kuNavy,
          secondary: kuCrimson,
          brightness: Brightness.dark,
        ),
      );
}
