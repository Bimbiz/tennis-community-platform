import 'dart:async';
import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;

import 'models.dart';

/// Address of the backend. For a real phone pass the address of the computer:
/// flutter run --dart-define=API_URL=http://192.168.1.10:8000
String defaultApiUrl() {
  const fromBuild = String.fromEnvironment('API_URL');
  if (fromBuild.isNotEmpty) return fromBuild;
  // The Android emulator sees the computer it runs on as 10.0.2.2.
  if (!kIsWeb && defaultTargetPlatform == TargetPlatform.android) {
    return 'http://10.0.2.2:8000';
  }
  return 'http://localhost:8000';
}

class ApiException implements Exception {
  const ApiException(this.message);
  final String message;

  @override
  String toString() => message;
}

/// All requests to the backend.
///
/// Prototype simplification: the acting player is sent in the X-User-Id header.
/// Sign-in with tokens (FR-16, FR-17) replaces it in milestone 3.
class ApiClient {
  ApiClient({http.Client? httpClient, String? baseUrl})
      : _http = httpClient ?? http.Client(),
        baseUrl = baseUrl ?? defaultApiUrl();

  final http.Client _http;
  final String baseUrl;
  int? userId;

  static const _timeout = Duration(seconds: 8);

  Future<List<Player>> players() async =>
      _list(await _get('/players'), Player.fromJson);

  Future<Player> player(int id) async =>
      Player.fromJson(_map(await _get('/players/$id')));

  Future<List<Tournament>> tournaments() async =>
      _list(await _get('/tournaments'), Tournament.fromJson);

  Future<TournamentDetails> tournamentDetails(int id) async {
    final tournament = Tournament.fromJson(_map(await _get('/tournaments/$id')));
    final matches =
        _list(await _get('/tournaments/$id/matches'), TennisMatch.fromJson);
    final standings =
        _list(await _get('/tournaments/$id/standings'), Standing.fromJson);
    return TournamentDetails(tournament, matches, standings);
  }

  Future<void> register(int tournamentId) =>
      _post('/tournaments/$tournamentId/registrations');

  Future<void> closeRegistration(int tournamentId) =>
      _post('/tournaments/$tournamentId/close-registration');

  Future<void> generateRound(int tournamentId) =>
      _post('/tournaments/$tournamentId/rounds');

  Future<void> finishTournament(int tournamentId) =>
      _post('/tournaments/$tournamentId/finish');

  Future<void> submitResult(int matchId, String score, int winnerId) =>
      _post('/matches/$matchId/result',
          body: {'score': score, 'winner_id': winnerId});

  Future<void> confirmResult(int matchId) => _post('/matches/$matchId/confirm');

  Future<void> disputeResult(int matchId) => _post('/matches/$matchId/dispute');

  Future<void> resolveDispute(int matchId, String score, int winnerId) =>
      _post('/matches/$matchId/resolve',
          body: {'score': score, 'winner_id': winnerId});

  Future<void> voidMatch(int matchId) =>
      _post('/matches/$matchId/resolve', body: {'void': true});

  Map<String, String> get _headers => {
        'Content-Type': 'application/json',
        if (userId != null) 'X-User-Id': '$userId',
      };

  Future<Object?> _get(String path) =>
      _send(() => _http.get(Uri.parse('$baseUrl$path'), headers: _headers));

  Future<Object?> _post(String path, {Map<String, Object?>? body}) =>
      _send(() => _http.post(
            Uri.parse('$baseUrl$path'),
            headers: _headers,
            body: body == null ? null : jsonEncode(body),
          ));

  Future<Object?> _send(Future<http.Response> Function() request) async {
    final http.Response response;
    try {
      response = await request().timeout(_timeout);
    } on TimeoutException {
      throw ApiException('The server at $baseUrl does not answer.');
    } on Exception {
      throw ApiException(
          'Cannot reach the server at $baseUrl. Is the backend running?');
    }
    Object? data;
    try {
      final text = utf8.decode(response.bodyBytes);
      data = text.isEmpty ? null : jsonDecode(text);
    } on FormatException {
      data = null;
    }
    if (response.statusCode >= 400) {
      throw ApiException(_errorText(data, response.statusCode));
    }
    return data;
  }

  /// FastAPI sends `detail` as a text, or as a list of field errors for status 422.
  static String _errorText(Object? data, int statusCode) {
    if (data is Map<String, dynamic>) {
      final detail = data['detail'];
      if (detail is String) return detail;
      if (detail is List && detail.isNotEmpty) {
        final first = detail.first;
        if (first is Map<String, dynamic> && first['msg'] is String) {
          return first['msg'] as String;
        }
      }
    }
    return 'Server error ($statusCode).';
  }

  static Map<String, dynamic> _map(Object? data) =>
      data! as Map<String, dynamic>;

  static List<T> _list<T>(
          Object? data, T Function(Map<String, dynamic>) fromJson) =>
      [for (final item in data! as List) fromJson(item as Map<String, dynamic>)];
}
