# macOS Text Replacements Sync Fix & Plist Exporter (2026-2027)

macOS built-in **Text Replacements** (`System Settings > Keyboard > Text Replacements`) sync through iCloud, which frequently stalls between work and personal Apple IDs and fails to trigger inside Terminal, VS Code, Slack, and Electron apps.

This lightweight Python utility exports your dragged `Text Substitutions.plist` file into clean CSV or JSON with optional leading `/` keyword safety so plain words never misfire.

- **Full troubleshooting & migration guide:** [slashtype.co/text-replacements-not-syncing](https://slashtype.co/text-replacements-not-syncing?utm_source=github-plist-fix)
- **Browser-based plist converter (no install):** [slashtype.co/snippet-converter](https://slashtype.co/snippet-converter?utm_source=github-plist-fix)
- **Native Swift Mac text expander (free 20 snippets, $39 once for 5 Macs, $240/yr flat Team for 25 Macs):** [slashtype.co/mac-text-replacements](https://slashtype.co/mac-text-replacements?utm_source=github-plist-fix)

## Usage

1. Open **System Settings > Keyboard > Text Replacements**, select all rows (`Cmd+A`), and drag them onto your Desktop to create `Text Substitutions.plist`.
2. Run:

```bash
python3 plist_export.py "Text Substitutions.plist" --prefix / > snippets.csv
```

3. Import `snippets.csv` or `Text Substitutions.plist` directly at [slashtype.co/app/import](https://slashtype.co/app/import?utm_source=github-plist-fix).
