import 'package:flutter/material.dart';

import '../api_client.dart';
import '../main.dart';
import '../models.dart';
import '../score.dart';
import '../widgets/async_view.dart';
import '../widgets/common.dart';
import '../widgets/score_form.dart';

class MatchPageData {
  const MatchPageData(this.details, this.match, this.player1, this.player2);

  final TournamentDetails details;
  final TennisMatch match;
  final Player player1;
  final Player player2;
}

/// Submit, confirm, dispute or resolve a match result (FR-27 to FR-29, FR-41).
/// What the user can do depends on the role in the match and on its status.
/// The backend checks the same rules again; the app only hides what is not allowed.
class MatchScreen extends StatefulWidget {
  const MatchScreen({
    super.key,
    required this.api,
    required this.tournamentId,
    required this.matchId,
  });

  final ApiClient api;
  final int tournamentId;
  final int matchId;

  @override
  State<MatchScreen> createState() => _MatchScreenState();
}

class _MatchScreenState extends State<MatchScreen> {
  final _view = GlobalKey<AsyncViewState<MatchPageData>>();
  bool _busy = false;

  Future<MatchPageData> _load() async {
    final details = await widget.api.tournamentDetails(widget.tournamentId);
    final match = details.matches.firstWhere((m) => m.id == widget.matchId);
    return MatchPageData(
      details,
      match,
      await widget.api.player(match.player1Id),
      await widget.api.player(match.player2Id!), // byes cannot be opened
    );
  }

  Future<void> _run(Future<void> Function() action, String success) async {
    setState(() => _busy = true);
    var message = success;
    try {
      await action();
    } on ApiException catch (e) {
      message = e.message;
    }
    if (!mounted) return;
    setState(() => _busy = false);
    showMessage(context, message);
    await _view.currentState?.reload();
  }

  Future<void> _askThenRun({
    required String question,
    required String button,
    required Future<void> Function() action,
    required String success,
  }) async {
    final agreed = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        content: Text(question),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(context).pop(false),
            child: const Text('Cancel'),
          ),
          TextButton(
            onPressed: () => Navigator.of(context).pop(true),
            child: Text(button),
          ),
        ],
      ),
    );
    if (agreed == true && mounted) await _run(action, success);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Match'),
        actions: [
          IconButton(
            tooltip: 'Refresh',
            onPressed: () => _view.currentState?.reload(),
            icon: const Icon(Icons.refresh),
          ),
        ],
      ),
      body: AsyncView<MatchPageData>(
        key: _view,
        load: _load,
        builder: (context, data) => SingleChildScrollView(
          physics: const AlwaysScrollableScrollPhysics(),
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                data.details.tournament.name,
                style: const TextStyle(
                  fontSize: 20,
                  fontWeight: FontWeight.w600,
                  color: darkGreen,
                ),
              ),
              Text('Singles, round ${data.match.roundNo}'),
              const SizedBox(height: 12),
              _resultCard(data),
              ..._actions(data),
            ],
          ),
        ),
      ),
    );
  }

  Widget _resultCard(MatchPageData data) {
    final m = data.match;
    final showScore = m.score != null && m.status != MatchStatus.voided;
    return AppCard(
      child: Column(
        children: [
          Row(
            children: [
              const Expanded(child: Text('Match result')),
              StatusLabel.match(m.status),
            ],
          ),
          const SizedBox(height: 16),
          Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Expanded(child: _side(data.player1, m)),
              const Padding(
                padding: EdgeInsets.only(top: 18),
                child: Text(
                  'VS',
                  style: TextStyle(fontSize: 18, color: brandGreen),
                ),
              ),
              Expanded(child: _side(data.player2, m)),
            ],
          ),
          if (showScore) ...[
            const Divider(height: 32),
            Text(
              m.score!,
              style: const TextStyle(fontSize: 26, fontWeight: FontWeight.w600),
            ),
            if (m.status == MatchStatus.pending)
              Text('Submitted by ${data.details.nameOf(m.submittedBy)}'),
          ],
        ],
      ),
    );
  }

  Widget _side(Player player, TennisMatch m) {
    final won = m.winnerId == player.id &&
        (m.status == MatchStatus.confirmed || m.status == MatchStatus.resolved);
    return Column(
      children: [
        PlayerAvatar(player.name, radius: 28),
        const SizedBox(height: 8),
        Text(
          player.id == widget.api.userId ? '${player.name} (you)' : player.name,
          textAlign: TextAlign.center,
        ),
        Text(
          formatLevel(player.displayedLevel),
          style: const TextStyle(
            fontSize: 30,
            fontWeight: FontWeight.w700,
            color: darkGreen,
          ),
        ),
        const Text('Level', style: TextStyle(fontSize: 12)),
        if (won) const StatusLabel('Winner'),
      ],
    );
  }

  List<Widget> _actions(MatchPageData data) {
    final m = data.match;
    final me = widget.api.userId;
    final isPlayer = m.hasPlayer(me);
    final isOrganizer = data.details.tournament.organizerId == me;

    switch (m.status) {
      case MatchStatus.scheduled:
        if (!isPlayer) {
          return const [_Note('The players have not entered the result yet.')];
        }
        return [
          const SectionTitle('Enter the score'),
          _scoreForm(
            data,
            button: 'Submit result',
            send: (score, winnerId) =>
                widget.api.submitResult(m.id, score, winnerId),
            success: 'Sent. Your opponent has to confirm the result.',
          ),
        ];

      case MatchStatus.pending:
        if (!isPlayer) {
          return const [_Note('Waiting for the opponent to confirm.')];
        }
        if (m.submittedBy == me) {
          return const [
            _Note(
              'Waiting for your opponent to confirm. '
              'Ratings will change after the confirmation.',
            ),
          ];
        }
        return [
          _Note(
            '${data.details.nameOf(m.submittedBy)} submitted this score. Is it correct?',
          ),
          FilledButton(
            onPressed: _busy
                ? null
                : () => _run(
                      () => widget.api.confirmResult(m.id),
                      'Confirmed. The levels are updated.',
                    ),
            child: const Text('Confirm'),
          ),
          const SizedBox(height: 8),
          OutlinedButton(
            onPressed: _busy
                ? null
                : () => _askThenRun(
                      question:
                          'Dispute this score? The organizer will decide the result.',
                      button: 'Dispute the score',
                      action: () => widget.api.disputeResult(m.id),
                      success: 'The organizer will resolve the dispute.',
                    ),
            child: const Text('Dispute'),
          ),
        ];

      case MatchStatus.disputed:
        if (!isOrganizer) {
          return const [
            _Note('The score is disputed. The organizer will decide.'),
          ];
        }
        return [
          if (isPlayer)
            const _Note(
              'You played in this match, so you can only void it (FR-41).',
            )
          else ...[
            const SectionTitle('Enter the correct score'),
            _scoreForm(
              data,
              button: 'Save the correct score',
              send: (score, winnerId) =>
                  widget.api.resolveDispute(m.id, score, winnerId),
              success: 'The dispute is resolved. The levels are updated.',
            ),
            const SizedBox(height: 8),
          ],
          OutlinedButton(
            onPressed: _busy
                ? null
                : () => _askThenRun(
                      question:
                          'Void this match? It will not count for points or levels.',
                      button: 'Void the match',
                      action: () => widget.api.voidMatch(m.id),
                      success: 'The match is void.',
                    ),
            child: const Text('Void'),
          ),
        ];

      case MatchStatus.confirmed:
        return const [
          _Note('Confirmed by the opponent. The levels are updated.'),
        ];
      case MatchStatus.resolved:
        return const [
          _Note('Resolved by the organizer. The levels are updated.'),
        ];
      case MatchStatus.voided:
        return const [
          _Note('Void. The match does not count for points or levels.'),
        ];
      case MatchStatus.bye:
        return const [_Note('No opponent in this round.')];
    }
  }

  Widget _scoreForm(
    MatchPageData data, {
    required String button,
    required Future<void> Function(String score, int winnerId) send,
    required String success,
  }) {
    return ScoreForm(
      player1Name: data.player1.name,
      player2Name: data.player2.name,
      buttonText: button,
      enabled: !_busy,
      onSubmit: (ScoreResult result) => _run(
        () => send(
          result.score,
          result.player1Won ? data.player1.id : data.player2.id,
        ),
        success,
      ),
    );
  }
}

class _Note extends StatelessWidget {
  const _Note(this.text);

  final String text;

  @override
  Widget build(BuildContext context) => AppCard(child: Text(text));
}
