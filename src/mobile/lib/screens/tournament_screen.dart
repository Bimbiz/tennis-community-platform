import 'package:flutter/material.dart';

import '../api_client.dart';
import '../main.dart';
import '../models.dart';
import '../widgets/async_view.dart';
import '../widgets/common.dart';
import 'match_screen.dart';

/// One tournament: registration, rounds and standings (FR-22, FR-25, FR-31).
/// The organizer also sees the button for the next step of the tournament.
class TournamentScreen extends StatefulWidget {
  const TournamentScreen({
    super.key,
    required this.api,
    required this.tournamentId,
  });

  final ApiClient api;
  final int tournamentId;

  @override
  State<TournamentScreen> createState() => _TournamentScreenState();
}

class _TournamentScreenState extends State<TournamentScreen> {
  final _view = GlobalKey<AsyncViewState<TournamentDetails>>();
  bool _busy = false;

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

  Future<void> _openMatch(TennisMatch match) async {
    await Navigator.of(context).push(
      MaterialPageRoute<void>(
        builder: (_) => MatchScreen(
          api: widget.api,
          tournamentId: widget.tournamentId,
          matchId: match.id,
        ),
      ),
    );
    if (mounted) await _view.currentState?.reload();
  }

  /// The single next step for the current user, or null if there is nothing to do.
  ({String label, Future<void> Function() action, String success})? _nextStep(
    TournamentDetails d,
  ) {
    final api = widget.api;
    final t = d.tournament;
    final isOrganizer = t.organizerId == api.userId;
    final roundsLeft = d.currentRound < t.roundsPlanned;

    switch (t.status) {
      case TournamentStatus.registrationOpen when isOrganizer:
        return (
          label: 'Close registration',
          action: () => api.closeRegistration(t.id),
          success: 'Registration is closed.',
        );
      case TournamentStatus.registrationOpen when !d.isRegistered(api.userId):
        return (
          label: 'Join the tournament',
          action: () => api.register(t.id),
          success: 'You are registered.',
        );
      case TournamentStatus.registrationClosed ||
              TournamentStatus.inProgress
          when isOrganizer && d.allResultsFinal && roundsLeft:
        return (
          label: 'Generate round ${d.currentRound + 1}',
          action: () => api.generateRound(t.id),
          success: 'Round ${d.currentRound + 1} is ready.',
        );
      case TournamentStatus.inProgress when isOrganizer && d.allResultsFinal:
        return (
          label: 'Finish the tournament',
          action: () => api.finishTournament(t.id),
          success: 'The tournament is finished.',
        );
      default:
        return null;
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Tournament'),
        actions: [
          IconButton(
            tooltip: 'Refresh',
            onPressed: () => _view.currentState?.reload(),
            icon: const Icon(Icons.refresh),
          ),
        ],
      ),
      body: AsyncView<TournamentDetails>(
        key: _view,
        load: () => widget.api.tournamentDetails(widget.tournamentId),
        builder: _content,
      ),
    );
  }

  Widget _content(BuildContext context, TournamentDetails d) {
    final t = d.tournament;
    final step = _nextStep(d);
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Text(
          t.name,
          style: const TextStyle(
            fontSize: 22,
            fontWeight: FontWeight.w600,
            color: darkGreen,
          ),
        ),
        const SizedBox(height: 8),
        Row(
          children: [
            StatusLabel(t.status.label),
            const SizedBox(width: 10),
            Expanded(
              child: Text(
                '${t.participants} participants, '
                'round ${d.currentRound} of ${t.roundsPlanned}',
              ),
            ),
          ],
        ),
        const SizedBox(height: 16),
        if (step != null)
          Padding(
            padding: const EdgeInsets.only(bottom: 8),
            child: FilledButton(
              onPressed: _busy ? null : () => _run(step.action, step.success),
              child: Text(step.label),
            ),
          ),
        for (var round = d.currentRound; round >= 1; round--) ...[
          SectionTitle('Round $round'),
          for (final m in d.matches)
            if (m.roundNo == round) _matchCard(d, m),
        ],
        const SectionTitle('Standings'),
        AppCard(
          child: Column(
            children: [
              for (final s in d.standings)
                Padding(
                  padding: const EdgeInsets.symmetric(vertical: 6),
                  child: Row(
                    children: [
                      SizedBox(width: 28, child: Text('${s.position}')),
                      Expanded(
                        child: Text(
                          s.playerId == widget.api.userId
                              ? '${s.name} (you)'
                              : s.name,
                        ),
                      ),
                      SizedBox(
                        width: 80,
                        child: Text('Level ${formatLevel(s.displayedLevel)}'),
                      ),
                      SizedBox(
                        width: 52,
                        child: Text(
                          '${s.points.toStringAsFixed(0)} pts',
                          textAlign: TextAlign.end,
                          style: const TextStyle(fontWeight: FontWeight.w600),
                        ),
                      ),
                    ],
                  ),
                ),
              if (d.standings.isEmpty) const Text('No participants yet.'),
            ],
          ),
        ),
      ],
    );
  }

  Widget _matchCard(TournamentDetails d, TennisMatch m) {
    final isMine = m.hasPlayer(widget.api.userId);
    return AppCard(
      onTap: m.status == MatchStatus.bye ? null : () => _openMatch(m),
      child: Row(
        children: [
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                if (isMine)
                  const Text(
                    'Your match',
                    style: TextStyle(fontSize: 12, color: brandGreen),
                  ),
                Text(
                  m.status == MatchStatus.bye
                      ? d.nameOf(m.player1Id)
                      : '${d.nameOf(m.player1Id)} vs ${d.nameOf(m.player2Id)}',
                  style: const TextStyle(fontWeight: FontWeight.w600),
                ),
                if (m.score != null && m.status != MatchStatus.voided)
                  Text(m.score!),
              ],
            ),
          ),
          const SizedBox(width: 8),
          StatusLabel.match(m.status),
        ],
      ),
    );
  }
}
