import 'package:flutter/material.dart';
import '../services/api_service.dart';

class DashboardScreen extends StatefulWidget {
  @override
  State<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends State<DashboardScreen> {
  Map<String, dynamic>? data;

  @override
  void initState() {
    super.initState();
    load();
  }

  load() async {
    data = await APIService().analyzeSample();
    setState(() {});
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text("QBPS Dashboard")),
      body: data == null
          ? Center(child: CircularProgressIndicator())
          : Column(
              children: [
                Text("Entropy: ${data!['entropy']}"),
                Text("State: ${data!['state']}"),
                Text("Decision Probability: ${data!['decision_probability']}"),
              ],
            ),
    );
  }
}

