// Data received from the backend. Field names follow the OpenAPI description at /docs.

enum TournamentStatus {
  draft('Draft'),
  registrationOpen('Registration open'),
  registrationClosed('Registration closed'),
  inProgress('In progress'),
  finished('Finished');

  const TournamentStatus(this.label);
  final String label;

  static TournamentStatus parse(String value) => switch (value) {
        'draft' => draft,
        'registration_open' => registrationOpen,
        'registration_closed' => registrationClosed,
        'in_progress' => inProgress,
        'finished' => finished,
        _ => throw FormatException('Unknown tournament status: $value'),
      };
}

enum MatchStatus {
  scheduled('Not played'),
  pending('Pending'),
  confirmed('Confirmed'),
  disputed('Disputed'),
  resolved('Resolved'),
  voided('Void'),
  bye('Bye');

  const MatchStatus(this.label);
  final String label;

  /// A final match does not block the next round.
  bool get isFinal => switch (this) {
        confirmed || resolved || voided || bye => true,
        scheduled || pending || disputed => false,
      };

  static MatchStatus parse(String value) => switch (value) {
        'scheduled' => scheduled,
        'pending' => pending,
        'confirmed' => confirmed,
        'disputed' => disputed,
        'resolved' => resolved,
        'void' => voided, // "void" is a reserved word in Dart
        'bye' => bye,
        _ => throw FormatException('Unknown match status: $value'),
      };
}

/// "3.0" everywhere: in a browser build a plain 3.0 would be printed as "3".
String formatLevel(double level) => level.toStringAsFixed(1);

class Player {
  const Player({
    required this.id,
    required this.name,
    required this.selfAssessedLevel,
    required this.displayedLevel,
    required this.provisional,
    required this.confirmedMatches,
  });

  factory Player.fromJson(Map<String, dynamic> json) => Player(
        id: json['id'] as int,
        name: json['name'] as String,
        selfAssessedLevel: (json['self_assessed_level'] as num).toDouble(),
        displayedLevel: (json['displayed_level'] as num).toDouble(),
        provisional: json['provisional'] as bool,
        confirmedMatches: json['confirmed_matches'] as int,
      );

  final int id;
  final String name;
  final double selfAssessedLevel;
  final double displayedLevel;
  final bool provisional;
  final int confirmedMatches;
}

class Tournament {
  const Tournament({
    required this.id,
    required this.name,
    required this.organizerId,
    required this.roundsPlanned,
    required this.status,
    required this.participants,
  });

  factory Tournament.fromJson(Map<String, dynamic> json) => Tournament(
        id: json['id'] as int,
        name: json['name'] as String,
        organizerId: json['organizer_id'] as int,
        roundsPlanned: json['rounds_planned'] as int,
        status: TournamentStatus.parse(json['status'] as String),
        participants: json['participants'] as int,
      );

  final int id;
  final String name;
  final int organizerId;
  final int roundsPlanned;
  final TournamentStatus status;
  final int participants;
}

/// Called TennisMatch because `Match` is already a class in dart:core.
class TennisMatch {
  const TennisMatch({
    required this.id,
    required this.tournamentId,
    required this.roundNo,
    required this.player1Id,
    required this.player2Id,
    required this.status,
    required this.score,
    required this.winnerId,
    required this.submittedBy,
  });

  factory TennisMatch.fromJson(Map<String, dynamic> json) => TennisMatch(
        id: json['id'] as int,
        tournamentId: json['tournament_id'] as int,
        roundNo: json['round_no'] as int,
        player1Id: json['player1_id'] as int,
        player2Id: json['player2_id'] as int?,
        status: MatchStatus.parse(json['status'] as String),
        score: json['score'] as String?,
        winnerId: json['winner_id'] as int?,
        submittedBy: json['submitted_by'] as int?,
      );

  final int id;
  final int tournamentId;
  final int roundNo;
  final int player1Id;
  final int? player2Id;
  final MatchStatus status;

  /// Sets separated by spaces, games of player 1 first, for example "6-4 3-6 7-5".
  final String? score;
  final int? winnerId;
  final int? submittedBy;

  bool hasPlayer(int? id) => id != null && (id == player1Id || id == player2Id);
}

class Standing {
  const Standing({
    required this.position,
    required this.playerId,
    required this.name,
    required this.points,
    required this.displayedLevel,
  });

  factory Standing.fromJson(Map<String, dynamic> json) => Standing(
        position: json['position'] as int,
        playerId: json['player_id'] as int,
        name: json['name'] as String,
        points: (json['points'] as num).toDouble(),
        displayedLevel: (json['displayed_level'] as num).toDouble(),
      );

  final int position;
  final int playerId;
  final String name;
  final double points;
  final double displayedLevel;
}

/// A tournament together with its matches and standings.
class TournamentDetails {
  const TournamentDetails(this.tournament, this.matches, this.standings);

  final Tournament tournament;
  final List<TennisMatch> matches;
  final List<Standing> standings;

  int get currentRound =>
      matches.fold(0, (last, m) => m.roundNo > last ? m.roundNo : last);

  bool get allResultsFinal => matches.every((m) => m.status.isFinal);

  bool isRegistered(int? playerId) =>
      standings.any((s) => s.playerId == playerId);

  String nameOf(int? playerId) {
    for (final s in standings) {
      if (s.playerId == playerId) return s.name;
    }
    return playerId == null ? 'No opponent' : 'Player $playerId';
  }
}
