import 'package:flutter_test/flutter_test.dart';
import 'package:tennis_app/score.dart';

void main() {
  test('two sets: score text and winner', () {
    final result = buildScore([(6, 4), (7, 5)]);
    expect(result.score, '6-4 7-5');
    expect(result.player1Won, isTrue);
  });

  test('player 2 can win; player 1 games stay first', () {
    final result = buildScore([(4, 6), (6, 3), (6, 7)]);
    expect(result.score, '4-6 6-3 6-7');
    expect(result.player1Won, isFalse);
  });

  test('match tie-break is allowed only instead of the third set', () {
    expect(buildScore([(6, 4), (3, 6), (10, 8)]).player1Won, isTrue);
    expect(buildScore([(6, 4), (3, 6), (12, 14)]).player1Won, isFalse);
    expect(() => buildScore([(10, 8), (6, 4)]), throwsA(isA<ScoreError>()));
  });

  test('impossible or unfinished scores are rejected', () {
    for (final sets in <List<SetGames>>[
      [],
      [(6, 0)],
      [(6, 5), (6, 0)],
      [(6, 6), (6, 0)],
      [(8, 6), (6, 0)],
      [(6, 4), (3, 6)], // one set each, no third set
      [(6, 4), (6, 4), (6, 4)], // already decided in two sets
      [(6, 4), (3, 6), (10, 9)],
    ]) {
      expect(() => buildScore(sets), throwsA(isA<ScoreError>()),
          reason: '$sets');
    }
  });
}
