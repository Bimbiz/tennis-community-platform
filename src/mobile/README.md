# Mobile application (prototype for the midterm review)

Flutter app for the core scenario: choose a player, open a tournament, submit a match result, confirm or dispute it as the opponent, and see the updated level. The organizer closes registration, generates Swiss rounds and resolves disputes.

Prototype simplification: there is no sign-in yet. The app sends the chosen player in the `X-User-Id` header; real accounts (FR-16, FR-17) come in milestone 3.

## Run

1. Start the backend and load the demo data (see the root `README.md`).
2. The first time only, create the platform folders. Existing files are not overwritten:

   ```
   cd src/mobile
   flutter create --project-name tennis_app --org kz.atc --platforms=android,web .
   ```

3. Start the app:

   ```
   flutter pub get
   flutter run
   ```

| Where it runs | Backend address |
|---|---|
| Android emulator | `http://10.0.2.2:8000`, set automatically |
| Browser (`flutter run -d chrome`) | `http://localhost:8000`, set automatically |
| Android phone in the same Wi-Fi | start the backend with `uvicorn app.main:app --host 0.0.0.0` and the app with `flutter run --dart-define=API_URL=http://COMPUTER_IP:8000` |

To show two players at once, run the app twice, for example in the emulator and in Chrome.

## Test

```
flutter analyze
flutter test
```

`test/score_test.dart` covers the score rules, `test/widget_test.dart` covers the match screen for each role against a fake server.

## Structure

- `lib/api_client.dart`: all requests to the backend
- `lib/models.dart`: data received from the backend
- `lib/score.dart`: score rules of a best-of-three match
- `lib/screens/`: player choice, tournament list, tournament, match, profile
- `lib/widgets/`: shared parts and the score form
