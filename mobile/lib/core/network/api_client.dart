import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiClient {
  // 10.0.2.2 maps to host localhost from Android Emulator
  static const String baseUrl = 'http://10.0.2.2:8080/api/v1';

  String? _accessToken;

  void setToken(String token) {
    _accessToken = token;
  }

  Map<String, String> get _headers => {
        'Content-Type': 'application/json',
        if (_accessToken != null) 'Authorization': 'Bearer $_accessToken',
      };

  Future<http.Response> post(String path, Map<String, dynamic> body) {
    return http.post(
      Uri.parse('$baseUrl$path'),
      headers: _headers,
      body: jsonEncode(body),
    );
  }

  Future<http.Response> get(String path) {
    return http.get(
      Uri.parse('$baseUrl$path'),
      headers: _headers,
    );
  }
}
