# Nobitex Scanner Android Repository · v7.9.12

## v7.9.12
Run `python3 start.py` (`py -3 start.py` on Windows) and open `http://127.0.0.1:8765/`. See [START-FA.md](START-FA.md) and [reports/REPORT-FA.md](reports/REPORT-FA.md).

The release repairs short WebSocket histories, separates technical triggers from authorized entries, adds selectable monitoring times and distinguishes an empty backtest from missing data. The Android project and build workflow are included as source, not a compiled APK.

## v7.9.9 — wider market discovery and separate entry authorization

- Removed the fixed 150-symbol ceiling from the active USDT market universe; the scanner rotates over the available active markets in dynamic 50-symbol tiers.
- Added observation-only forming opportunities that do not require a completed risk model and cannot authorize a trade.
- Separated strategy-context diagnostics from universal execution gates. Support proximity is no longer a blanket condition for every strategy; spread, valid data, quote freshness, volume, resistance room, net R/R, Snapshot integrity, confirmed cost assumptions, stop validity and position sizing remain required for entry.
- Prioritized WebSocket subscriptions within a 440-channel budget: up to 130 symbols for 1h/4h candles and 55 candidates for 5m/15m candles and order-book depth. Other symbols are refreshed through the shared REST queue.
- Recompute the opportunity and canonical Snapshot after live quote changes and newly closed WebSocket candles.
- Expanded scan diagnostics for market coverage, data quality, discovery stages, execution blockers, retries, errors and scan timing.
- The full audit and implementation limits are documented in `AUDIT-FA.md`.

## Important scope limits

The 5m/15m WebSocket stream is not subscribed for every market simultaneously. Order-book depth is limited to prioritized candidates, and the trade tape is subscribed for the opened detail symbol. The full BOS/CHOCH/MSS, Fair Value Gap, Order Block and Premium/Discount modules are not implemented as tested independent engines. Stop placement still uses the current 1h/4h ATR and recent-candle model; it has not been replaced by a 5m/15m structure model without a dedicated backtest. Live Nobitex connectivity, out-of-sample backtests and a physical Android installation were not tested in this build environment.

The requested `منبع.pdf` / Simple Trading Book file was not present among the accessible inputs. See `SOURCE-BOOK-NOTE-FA.md`; do not treat the book as reviewed or integrated.

## Build Android APK

1. Extract the complete ZIP and upload all its contents to the root of a GitHub repository.
2. Keep `.github/workflows/build-android.yml` at this exact path.
3. Open **Actions** → **Build Nobitex Android APK**.
4. Run the workflow (or push to `main` / `master`).
5. After a successful run, download `nobitex-v7.9.12-android-debug-apk` from the workflow Artifacts.

The repository contains source and a GitHub Actions workflow, not a prebuilt APK. The workflow builds a debug APK and does not require signing secrets.

## Local checks

Requires Node.js 22:

```bash
npm run validate
```

To prepare and build locally after installing dependencies:

```bash
npm install
npm run android:prepare
cd android
./gradlew assembleDebug
```

## Security and operation

- Use a Nobitex API key with **READ-only** permission.
- Never commit API keys, private keys, passwords, keystores or signing credentials.
- No automatic buy/sell order submission or withdrawal capability is included.
- Web background operation depends on the tab remaining open and the browser's scheduling policy. Native Android monitoring must be checked on the actual device, including Doze and vendor battery policies.
- Read `SECURITY.md` before publishing the repository.

## Prior capabilities retained

The project retains the Capacitor wrapper, local watchlist, detail charts, per-timeframe analysis, risk settings, local diagnostics, signal filters, backtest tools, smart 15/30/45/60-minute sessions, and existing notification and native bridge components. The execution engine remains a decision-support tool; surveillance and forming states are not buy authorizations.
