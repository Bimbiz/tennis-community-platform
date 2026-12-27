import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import '../score.dart';
import 'common.dart';

/// Games of both players for up to three sets. The winner is worked out from the score.
class ScoreForm extends StatefulWidget {
  const ScoreForm({
    super.key,
    required this.player1Name,
    required this.player2Name,
    required this.buttonText,
    required this.enabled,
    required this.onSubmit,
  });

  final String player1Name;
  final String player2Name;
  final String buttonText;
  final bool enabled;
  final void Function(ScoreResult result) onSubmit;

  @override
  State<ScoreForm> createState() => _ScoreFormState();
}

class _ScoreFormState extends State<ScoreForm> {
  static const _setCount = 3;

  // Two fields per set: player 1, player 2.
  final _fields = List.generate(_setCount * 2, (_) => TextEditingController());
  String? _error;

  @override
  void dispose() {
    for (final field in _fields) {
      field.dispose();
    }
    super.dispose();
  }

  void _submit() {
    try {
      final sets = <SetGames>[];
      for (var i = 0; i < _setCount; i++) {
        final a = _fields[i * 2].text;
        final b = _fields[i * 2 + 1].text;
        if (a.isEmpty && b.isEmpty) continue;
        if (a.isEmpty || b.isEmpty) {
          throw ScoreError('Set ${i + 1}: enter the games of both players.');
        }
        if (sets.length < i) {
          throw const ScoreError('Fill in the sets in order.');
        }
        sets.add((int.parse(a), int.parse(b)));
      }
      final result = buildScore(sets);
      setState(() => _error = null);
      widget.onSubmit(result);
    } on ScoreError catch (e) {
      setState(() => _error = e.message);
    }
  }

  @override
  Widget build(BuildContext context) {
    return AppCard(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              const SizedBox(width: 56),
              Expanded(
                child: Text(widget.player1Name, textAlign: TextAlign.center),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Text(widget.player2Name, textAlign: TextAlign.center),
              ),
            ],
          ),
          for (var i = 0; i < _setCount; i++)
            Padding(
              padding: const EdgeInsets.only(top: 10),
              child: Row(
                children: [
                  SizedBox(width: 56, child: Text('Set ${i + 1}')),
                  Expanded(child: _field(i, 1)),
                  const SizedBox(width: 12),
                  Expanded(child: _field(i, 2)),
                ],
              ),
            ),
          const SizedBox(height: 8),
          const Text(
            'Leave set 3 empty if the match ended in two sets.',
            style: TextStyle(fontSize: 12),
          ),
          if (_error != null)
            Padding(
              padding: const EdgeInsets.only(top: 8),
              child: Text(
                _error!,
                style: TextStyle(color: Theme.of(context).colorScheme.error),
              ),
            ),
          const SizedBox(height: 12),
          FilledButton(
            onPressed: widget.enabled ? _submit : null,
            child: Text(widget.buttonText),
          ),
        ],
      ),
    );
  }

  Widget _field(int set, int player) {
    return TextField(
      key: ValueKey('set${set + 1}-player$player'),
      controller: _fields[set * 2 + player - 1],
      keyboardType: TextInputType.number,
      textAlign: TextAlign.center,
      inputFormatters: [
        FilteringTextInputFormatter.digitsOnly,
        LengthLimitingTextInputFormatter(2),
      ],
      decoration: const InputDecoration(
        border: OutlineInputBorder(),
        isDense: true,
      ),
    );
  }
}
