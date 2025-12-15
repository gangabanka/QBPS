import 'dart:convert';
import 'package:http/http.dart' as http;

class APIService {
  Future<Map<String, dynamic>> analyzeSample() async {
    final body = {
      "actions": ["WA","IG","WA","YT"],
      "behavior_freq": [12,11,10,14],
      "before": 10,
      "after": 17,
      "hrv": 55,
      "sleep_quality": 0.8,
      "resting_hr": 65,
      "mood_penalty": 0.05
    };

    final res = await http.post(
      Uri.parse("http://localhost:8000/analyze"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode(body),
    );

    return jsonDecode(res.body);
  }
}
