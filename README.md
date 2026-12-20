# macOS Text Replacements Sync Fix & Plist Exporter (2026-2027)

> **Now Live on Setapp & Official Extensions (Dec 2026):** [Slashtype for Mac is live on Setapp](https://slashtype.co/setapp?utm_source=github-mac-text-replacements-sync-fix&utm_medium=readme&utm_campaign=mac-editions) (standalone purchase for up to 3 Macs), direct download ($39 once for life on 5 Macs, or $240/yr flat for 25-Mac teams at [slashtype.co](https://slashtype.co)), [Official Raycast Store Extension](https://www.raycast.com/slashtype/slashtype), [Alfred Workflow](https://slashtype.co/alfred-snippets), and [open-source Edge & Firefox browser extensions](https://slashtype.co/browser-extension).
macOS built-in **Text Replacements** (`System Settings > Keyboard > Text Replacements`) sync through iCloud, which frequently stalls between work and personal Apple IDs and fails to trigger inside Terminal, VS Code, Slack, and Electron apps.

This lightweight Python utility exports your dragged `Text Substitutions.plist` file into clean CSV or JSON with optional leading `/` keyword safety so plain words never misfire.

- **Full troubleshooting & migration guide:** [slashtype.co/text-replacements-not-syncing](https://slashtype.co/text-replacements-not-syncing?utm_source=github-plist-fix)
- **Browser-based plist converter (no install):** [slashtype.co/snippet-converter](https://slashtype.co/snippet-converter?utm_source=github-plist-fix)
- **Native Swift Mac text expander (free 20 snippets, $39 once for 5 Macs, $240/yr flat Team for 25 Macs):** [slashtype.co/mac-text-replacements](https://slashtype.co/mac-text-replacements?utm_source=github-plist-fix)

## When the two Macs have different shortcuts

Export Text Substitutions.plist on both Macs first. Review differences and keep both versions of a shortcut under separate keywords when needed. [Compare both exports locally](https://slashtype.co/merge-snippets?utm_source=github-plist-fix&utm_medium=readme&utm_campaign=two-macs) and download the merged JSON for free. Your original files stay unchanged.

## Usage

1. Open **System Settings > Keyboard > Text Replacements**, select all rows (`Cmd+A`), and drag them onto your Desktop to create `Text Substitutions.plist`.
2. Run:

```bash
python3 plist_export.py "Text Substitutions.plist" --prefix / > snippets.csv
```

3. Import `snippets.csv` or `Text Substitutions.plist` directly at [slashtype.co/app/import](https://slashtype.co/app/import?utm_source=github-plist-fix).
## Official Slashtype Install Channels

Use the same cloud-synced snippet library across macOS, launchers, and browsers:

- **macOS App (Apple Developer ID signed & notarized)**: https://slashtype.co/download/Slashtype.dmg?utm_source=github
- **Homebrew Cask**: `brew install --cask founden-bot/slashtype/slashtype`
- **Raycast Store Extension**: https://www.raycast.com/slashtype/slashtype
- **Alfred Workflow**: https://slashtype.co/download/Slashtype.alfredworkflow?utm_source=github
- **Firefox Add-ons (Windows, Linux, macOS)**: https://addons.mozilla.org/addon/slashtype-text-expander/
- **Microsoft Edge Add-ons (Windows, Linux, macOS)**: https://microsoftedge.microsoft.com/addons/detail/lpmliicfbpblhgjpckomlainmdkkcbbp
- **Browser Extension Overview**: https://slashtype.co/browser-extension?utm_source=github
- **Free Zero-Login Snippet Converter (TextExpander, Raycast, Alfred, Espanso, aText, macOS .plist)**: https://slashtype.co/snippet-converter?utm_source=github
