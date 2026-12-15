# Profile redesign audit

## What changed

| Before | After |
| --- | --- |
| The header introduced job areas; the cards repeated their labels. | A plain-English value proposition and readable links lead into four evidence-backed case studies. |
| Decorative project graphics used similar blocks. | Each project has a diagram of its actual workflow and a text fallback. |
| About and stack read like separate inventories. | A short narrative, connected engineering principles, a capability map, and a factual journey. |
| Daily generation included the hero and other static artwork. | Separate brand renderer; workflow stages only six activity assets. |
| Snapshot refresh could overwrite a good card after a failed calendar fetch. | Bounded retry and snapshot retention, date labels, no forced writes. |

## Evidence and limits

Sources: [portfolio](https://ritheshntech-lang.github.io/RITHESH/), [résumé](https://ritheshntech-lang.github.io/RITHESH/resume.html), [public WhatsApp export](https://github.com/ritheshntech-lang/Whatsapp-Agent-Community-), [lab index](https://github.com/ritheshntech-lang/RITHESH/tree/main/portfolio-builds), and [verification notes](https://github.com/ritheshntech-lang/RITHESH/blob/main/portfolio-builds/VERIFICATION.md). The public workflow export does not establish a deployment, and the lab verification does not establish a production result. The existing portrait is the original checked-in public image; no claim of higher-resolution recovery is made.

## Quality rubric

Subjective design assessments, not recruiter feedback or industry rankings. Anchors: 10 means clear with no material gap under this brief, 8 means useful with one remaining tradeoff, 6 means a significant missing check or feature.

| Dimension | /10 | Criterion |
| --- | ---: | --- |
| First impression | 9 | Visible name, value and routes before details |
| Identity | 9 | Clear automation and reliability focus |
| Visual design | 9 | Consistent spacing, accents, typography and two palettes |
| Storytelling | 9 | Projects precede methods, journey and contact |
| Human connection | 8 | Personal motivation without invented hobbies |
| Professional credibility | 9 | Work and training are stated without title inflation |
| Technical credibility | 9 | Architecture and test boundaries are explicit |
| Recruiter appeal | 9 | Four reviewable samples and quick résumé link |
| Non-technical readability | 9 | Each case starts with a problem in plain language |
| Project presentation | 9 | Purposeful diagrams, status, source and demo notes |
| Mobile experience | 8 | Text remains readable even if GitHub scales images |
| Accessibility | 9 | Text alternatives, standard links, static artwork, contrast |
| Performance | 9 | Self-contained SVGs and no third-party widgets |
| Authenticity | 10 | Claims trace to public evidence, synthetic results labeled |
| Maintainability | 9 | Shared tokens, test suite and isolated refresh |
| Memorability | 8 | Consistent focus on making failure recoverable |

## Validation before publication

- Inspected the checked-in 374 × 512 portrait; used the stored JPEG bytes without generating or sharpening facial details.
- Ran eight unit tests covering assets, SVG parsing, retries, stale-snapshot retention, privacy filters, streak calculation, and unchanged output.
- Rendered the README in Chromium at 390, 768 and 1440 px in both palettes: all nine rendered images loaded at each size, without horizontal overflow. Visually reviewed representative screenshots.
- GitHub and GitHub Pages links returned HTTP 200. LinkedIn returned HTTP 999 to the automated check, so its known profile URL was retained but its live page was not independently verified.
- The staging preview used rendered Markdown and responsive styles; it does not replace checking GitHub’s live profile.
