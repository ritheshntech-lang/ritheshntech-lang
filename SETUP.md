# Install the GitHub profile

1. Create a public GitHub repository under **ritheshntech-lang**, named exactly **ritheshntech-lang** (not RITHESH).
2. Copy the package contents, including hidden folder `.github`, to the repository root. Commit to `main`. On the profile Overview, GitHub renders the root README automatically.
3. Under Actions → Refresh profile cards, use Run workflow (the same workflow is scheduled daily). It writes only generated cards using the repository's built-in token. If organization policy blocks that write, leave the included snapshot in place rather than broadening permissions indiscriminately.

Already generated cards work without API keys. The contribution calendar and streak only render when GitHub's GraphQL calendar query succeeds. If the standard repository token cannot read it, the streak card links readers to the official profile graph; no synthetic stats are published. The language grid uses actual language bytes for owned, non-fork public repos, excluding the profile repo itself.

To rebuild locally: `python -m pip install -r profile/requirements.txt`, then `python profile/generate.py`. The profile portrait source is the already-public portfolio portrait. To change the artwork, replace `profile/avatar.jpg` with a square photo you want public, then regenerate.
