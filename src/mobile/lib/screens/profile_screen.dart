import 'package:flutter/material.dart';

import '../api_client.dart';
import '../main.dart';
import '../models.dart';
import '../widgets/async_view.dart';
import '../widgets/common.dart';

/// The player's level and number of confirmed matches (FR-01, FR-04, FR-33).
class ProfileScreen extends StatefulWidget {
  const ProfileScreen({super.key, required this.api});

  final ApiClient api;

  @override
  State<ProfileScreen> createState() => _ProfileScreenState();
}

class _ProfileScreenState extends State<ProfileScreen> {
  final _view = GlobalKey<AsyncViewState<Player>>();

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Player profile'),
        actions: [
          IconButton(
            tooltip: 'Refresh',
            onPressed: () => _view.currentState?.reload(),
            icon: const Icon(Icons.refresh),
          ),
        ],
      ),
      body: AsyncView<Player>(
        key: _view,
        load: () => widget.api.player(widget.api.userId!),
        builder: (context, player) => ListView(
          padding: const EdgeInsets.all(16),
          children: [
            Row(
              children: [
                PlayerAvatar(player.name, radius: 40),
                const SizedBox(width: 16),
                Expanded(
                  child: Text(
                    player.name,
                    style: const TextStyle(
                      fontSize: 22,
                      fontWeight: FontWeight.w600,
                      color: darkGreen,
                    ),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 20),
            AppCard(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    children: [
                      const Expanded(child: Text('NTRP-style level')),
                      // Until the first confirmed match the level is only the player's own estimate.
                      if (player.confirmedMatches == 0)
                        const StatusLabel(
                          'Self-assessed',
                          color: Color(0xFF5F6B64),
                        )
                      else if (player.provisional)
                        const StatusLabel(
                          'Provisional',
                          color: Color(0xFF5F6B64),
                        ),
                    ],
                  ),
                  Text(
                    formatLevel(player.displayedLevel),
                    style: const TextStyle(
                      fontSize: 42,
                      fontWeight: FontWeight.w700,
                      color: darkGreen,
                    ),
                  ),
                  if (player.confirmedMatches > 0)
                    Text(
                      'Self-assessed at the start: ${formatLevel(player.selfAssessedLevel)}',
                    ),
                ],
              ),
            ),
            AppCard(
              child: Row(
                children: [
                  const Expanded(child: Text('Confirmed matches')),
                  Text(
                    '${player.confirmedMatches}',
                    style: const TextStyle(
                      fontSize: 20,
                      fontWeight: FontWeight.w600,
                      color: brandGreen,
                    ),
                  ),
                ],
              ),
            ),
            const Text(
              'The level changes only after a result is confirmed by the opponent '
              'or resolved by the organizer.',
            ),
          ],
        ),
      ),
    );
  }
}
