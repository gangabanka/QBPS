import 'package:flutter/material.dart';
import 'screens/dashboard.dart';

void main() {
  runApp(QBPSApp());
}

class QBPSApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: DashboardScreen(),
      debugShowCheckedModeBanner: false,
    );
  }
}
