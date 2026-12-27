import 'package:flutter/material.dart';

import '../api_client.dart';
import '../models.dart';
import '../widgets/async_view.dart';
import '../widgets/common.dart';
import 'tournament_screen.dart';

/// Published tournaments, newest first (FR-09, FR-20).
class TournamentListScreen extends StatefulWidget {
  const TournamentListScreen({super.key, required this.api});

  final ApiClient api;

  @override
  State<TournamentListScreen> createState() => _TournamentListScreenState();
}

class _TournamentListScreenState extends State<TournamentListScreen> {
  final _view = GlobalKey<AsyncViewState<List<Tournament>>>();

  Future<void> _open(Tournament tournament) async {
    await Navigator.of(context).push(
      MaterialPageRoute<void>(
        builder: (_) =>
            TournamentScreen(api: widget.api, tournamentId: tournament.id),
      ),
    );
    if (mounted) await _view.currentState?.reload();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Tournaments'),
        actions: [
          IconButton(
            tooltip: 'Refresh',
            onPressed: () => _view.currentState?.reload(),
            icon: const Icon(Icons.refresh),
          ),
        ],
      ),
      body: AsyncView<List<Tournament>>(
        key: _view,
        load: widget.api.tournaments,
        builder: (context, tournaments) => ListView(
          padding: const EdgeInsets.all(16),
          children: [
            if (tournaments.isEmpty)
              const Text('No published tournaments yet.'),
            for (final t in tournaments)
              AppCard(
                onTap: () => _open(t),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      t.name,
                      style: const TextStyle(
                        fontSize: 17,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                    const SizedBox(height: 8),
                    StatusLabel(t.status.label),
                    const SizedBox(height: 8),
                    Text(
                      '${t.participants} participants, ${t.roundsPlanned} Swiss rounds',
                    ),
                  ],
                ),
              ),
          ],
        ),
      ),
    );
  }
}
