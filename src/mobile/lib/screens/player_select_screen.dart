import 'package:flutter/material.dart';

import '../api_client.dart';
import '../models.dart';
import '../widgets/async_view.dart';
import '../widgets/common.dart';
import 'home_screen.dart';

/// Replaces sign-in in the prototype: choose who is using the app.
class PlayerSelectScreen extends StatefulWidget {
  const PlayerSelectScreen({super.key, required this.api});

  final ApiClient api;

  @override
  State<PlayerSelectScreen> createState() => _PlayerSelectScreenState();
}

class _PlayerSelectScreenState extends State<PlayerSelectScreen> {
  final _view = GlobalKey<AsyncViewState<List<Player>>>();

  Future<void> _choose(Player player) async {
    widget.api.userId = player.id;
    await Navigator.of(context).push(
      MaterialPageRoute<void>(builder: (_) => HomeScreen(api: widget.api)),
    );
    widget.api.userId = null;
    if (mounted) await _view.currentState?.reload();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Choose a player'),
        actions: [
          IconButton(
            tooltip: 'Refresh',
            onPressed: () => _view.currentState?.reload(),
            icon: const Icon(Icons.refresh),
          ),
        ],
      ),
      body: AsyncView<List<Player>>(
        key: _view,
        load: widget.api.players,
        builder: (context, players) => ListView(
          padding: const EdgeInsets.all(16),
          children: [
            const Padding(
              padding: EdgeInsets.only(bottom: 16),
              child: Text(
                'Demo sign-in. Real accounts are planned for milestone 3.',
              ),
            ),
            if (players.isEmpty)
              const Text(
                'There are no players yet. Run scripts/demo_seed.py and refresh.',
              ),
            for (final player in players)
              AppCard(
                onTap: () => _choose(player),
                child: Row(
                  children: [
                    PlayerAvatar(player.name),
                    const SizedBox(width: 14),
                    Expanded(
                      child: Text(
                        '${player.name} (id ${player.id})',
                        style: const TextStyle(
                          fontSize: 16,
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                    ),
                    Text('Level ${formatLevel(player.displayedLevel)}'),
                  ],
                ),
              ),
          ],
        ),
      ),
    );
  }
}
