// Score rules of a best-of-three match. No Flutter code here, so the rules are easy to test.

/// One set: games of player 1 and games of player 2.
typedef SetGames = (int, int);

class ScoreResult {
  const ScoreResult(this.score, this.player1Won);

  /// In the format of the backend: "6-4 3-6 10-8", games of player 1 first.
  final String score;
  final bool player1Won;
}

class ScoreError implements Exception {
  const ScoreError(this.message);
  final String message;

  @override
  String toString() => message;
}

/// 6-0 to 6-4, 7-5 or 7-6.
bool isRegularSet(int a, int b) {
  final high = a > b ? a : b;
  final low = a > b ? b : a;
  return (high == 6 && low <= 4) || (high == 7 && (low == 5 || low == 6));
}

/// A match tie-break to 10 points, played instead of the third set: 10-0 to 10-8, 11-9, 12-10 and so on.
bool isMatchTiebreak(int a, int b) {
  final high = a > b ? a : b;
  final low = a > b ? b : a;
  return (high == 10 && low <= 8) || (high > 10 && high - low == 2);
}

/// Checks the sets and returns the score text with the winner, or throws [ScoreError].
ScoreResult buildScore(List<SetGames> sets) {
  if (sets.length < 2 || sets.length > 3) {
    throw const ScoreError('Enter two or three sets.');
  }
  var won1 = 0;
  var won2 = 0;
  for (var i = 0; i < sets.length; i++) {
    final (a, b) = sets[i];
    final valid = isRegularSet(a, b) || (i == 2 && isMatchTiebreak(a, b));
    if (!valid) {
      throw ScoreError('Set ${i + 1}: $a-$b is not a possible tennis score.');
    }
    if (i == 2 && (won1 == 2 || won2 == 2)) {
      throw const ScoreError(
          'The match was decided in two sets, so clear the third one.');
    }
    if (a > b) {
      won1++;
    } else {
      won2++;
    }
  }
  if (won1 < 2 && won2 < 2) {
    throw const ScoreError('Each player won a set, so enter the third one.');
  }
  return ScoreResult(sets.map((s) => '${s.$1}-${s.$2}').join(' '), won1 == 2);
}
