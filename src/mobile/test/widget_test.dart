// Match screen against a fake server: who sees which buttons, and what is sent.

import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:tennis_app/api_client.dart';
import 'package:tennis_app/screens/match_screen.dart';

/// One match between Aliya (id 1) and Bolat (id 2); Olga (id 9) is the organizer.
class FakeServer {
  FakeServer({this.status = 'scheduled', this.submittedBy});

  String status;
  int? submittedBy;
  String? score;
  final List<http.Request> posts = [];

  http.Client get client => MockClient((request) async {
        final path = request.url.path;
        if (request.method == 'POST') {
          posts.add(request);
          if (path.endsWith('/result')) {
            status = 'pending';
            submittedBy = int.parse(request.headers['X-User-Id']!);
            score = (jsonDecode(request.body) as Map)['score'] as String;
          } else if (path.endsWith('/confirm')) {
            status = 'confirmed';
          } else if (path.endsWith('/dispute')) {
            status = 'disputed';
          }
          return _json(_match());
        }
        return _json(switch (path) {
          '/tournaments/5' => {
              'id': 5,
              'name': 'Winter Cup',
              'organizer_id': 9,
              'rounds_planned': 3,
              'status': 'in_progress',
              'participants': 2,
            },
          '/tournaments/5/matches' => [_match()],
          '/tournaments/5/standings' => [_standing(1, 'Aliya'), _standing(2, 'Bolat')],
          '/players/1' => _player(1, 'Aliya'),
          '/players/2' => _player(2, 'Bolat'),
          _ => throw StateError('Unexpected request: $path'),
        });
      });

  static http.Response _json(Object data) => http.Response(
        jsonEncode(data),
        200,
        headers: {'content-type': 'application/json'},
      );

  Map<String, Object?> _match() => {
        'id': 7,
        'tournament_id': 5,
        'round_no': 1,
        'player1_id': 1,
        'player2_id': 2,
        'status': status,
        'score': score ?? (status == 'scheduled' ? null : '6-4 6-3'),
        'winner_id': status == 'scheduled' ? null : 1,
        'submitted_by': submittedBy,
      };

  static Map<String, Object?> _standing(int id, String name) => {
        'position': id,
        'player_id': id,
        'name': name,
        'points': 0.0,
        'displayed_level': 3.5,
      };

  static Map<String, Object?> _player(int id, String name) => {
        'id': id,
        'name': name,
        'self_assessed_level': 3.5,
        'displayed_level': 3.5,
        'provisional': true,
        'confirmed_matches': 0,
      };
}

Future<void> openMatch(WidgetTester tester, FakeServer server, int userId) async {
  final api = ApiClient(httpClient: server.client, baseUrl: 'http://test')
    ..userId = userId;
  await tester.pumpWidget(
    MaterialApp(home: MatchScreen(api: api, tournamentId: 5, matchId: 7)),
  );
  await tester.pumpAndSettle();
}

Future<void> tapText(WidgetTester tester, String text) async {
  await tester.ensureVisible(find.text(text));
  await tester.pumpAndSettle();
  await tester.tap(find.text(text));
  await tester.pumpAndSettle();
}

void main() {
  testWidgets('a player submits a score and then waits for the opponent', (tester) async {
    final server = FakeServer();
    await openMatch(tester, server, 1);
    for (final (field, games) in [
      ('set1-player1', '6'),
      ('set1-player2', '4'),
      ('set2-player1', '6'),
      ('set2-player2', '3'),
    ]) {
      await tester.enterText(find.byKey(ValueKey(field)), games);
    }
    await tapText(tester, 'Submit result');

    final sent = server.posts.single;
    expect(sent.url.path, '/matches/7/result');
    expect(jsonDecode(sent.body), {'score': '6-4 6-3', 'winner_id': 1});
    expect(find.textContaining('Waiting for your opponent'), findsOneWidget);
    expect(find.text('Confirm'), findsNothing);
  });

  testWidgets('an impossible score is not sent', (tester) async {
    final server = FakeServer();
    await openMatch(tester, server, 1);
    await tester.enterText(find.byKey(const ValueKey('set1-player1')), '6');
    await tester.enterText(find.byKey(const ValueKey('set1-player2')), '5');
    await tester.enterText(find.byKey(const ValueKey('set2-player1')), '6');
    await tester.enterText(find.byKey(const ValueKey('set2-player2')), '0');
    await tapText(tester, 'Submit result');

    expect(server.posts, isEmpty);
    expect(find.textContaining('not a possible tennis score'), findsOneWidget);
  });

  testWidgets('the opponent confirms the result', (tester) async {
    final server = FakeServer(status: 'pending', submittedBy: 1);
    await openMatch(tester, server, 2);
    await tapText(tester, 'Confirm');

    expect(server.posts.single.url.path, '/matches/7/confirm');
    expect(server.posts.single.headers['X-User-Id'], '2');
    expect(find.text('Confirmed'), findsOneWidget);
  });

  testWidgets('a dispute is sent only after the question is accepted', (tester) async {
    final server = FakeServer(status: 'pending', submittedBy: 1);
    await openMatch(tester, server, 2);
    await tapText(tester, 'Dispute');
    expect(server.posts, isEmpty);
    await tapText(tester, 'Dispute the score');

    expect(server.posts.single.url.path, '/matches/7/dispute');
  });

  testWidgets('the organizer can correct or void a disputed result', (tester) async {
    await openMatch(tester, FakeServer(status: 'disputed', submittedBy: 1), 9);
    expect(find.text('Save the correct score'), findsOneWidget);
    expect(find.text('Void'), findsOneWidget);
  });

  testWidgets('players cannot resolve their own dispute', (tester) async {
    await openMatch(tester, FakeServer(status: 'disputed', submittedBy: 1), 1);
    expect(find.text('Save the correct score'), findsNothing);
    expect(find.text('Void'), findsNothing);
  });
}
