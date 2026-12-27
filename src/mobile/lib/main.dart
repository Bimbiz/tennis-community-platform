import 'package:flutter/material.dart';

import 'api_client.dart';
import 'screens/player_select_screen.dart';

void main() => runApp(TennisApp(api: ApiClient()));

/// Colours of the Figma prototype.
const brandGreen = Color(0xFF247B4B);
const darkGreen = Color(0xFF17503A);
const pageBackground = Color(0xFFF8FAF7);

class TennisApp extends StatelessWidget {
  const TennisApp({super.key, required this.api});

  final ApiClient api;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Amateur Tennis Community',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: brandGreen,
          primary: brandGreen,
        ),
        scaffoldBackgroundColor: pageBackground,
        appBarTheme: const AppBarTheme(
          backgroundColor: pageBackground,
          foregroundColor: darkGreen,
          centerTitle: false,
        ),
      ),
      home: PlayerSelectScreen(api: api),
    );
  }
}
