# Saved versions of the Yoga by Nats website

Every version is saved as its own branch named `version/...`. The live site uses `main`.

| Version | Date | What it is |
| --- | --- | --- |
| `version/v01-first-site` | 6 Dec, 14:30 | First site: story, avatar quiz, booking |
| `version/v02-share-and-leads` | 6 Dec, 15:11 | Share links, story card, friend compare, lead capture, SEO |
| `version/v03-whatsapp-video` | 6 Dec, 15:18 | WhatsApp number and intro video |
| `version/v04-instagram-email` | 6 Dec, 15:44 | Instagram and email |
| `version/v05-google-sheet` | 6 Dec, 16:03 | Google Sheet lead capture |
| `version/v06-calendar` | 6 Dec, 16:06 | Cal.com booking |
| `version/v07-visitor-stats` | 6 Dec, 16:08 | GoatCounter visitor stats |
| `version/v08-qa-fixes` | 6 Dec, 16:13 | Full QA fixes |
| `version/v09-open-at-top` | 6 Dec, 16:23 | Page always opens at the top |
| `version/v10-no-music` | 6 Dec, 16:32 | Music removed, revolving icons fixed |
| `version/v11-natasha-name` | 6 Dec, 16:37 | Natasha's name in personal text (last "polished" design) |
| `version/v12-personal-redesign` | 7 Dec, 22:30 | Personal redesign: Natasha's voice, polaroid video, warm paper look |
| `version/v13-final-brief` | 9 Dec | Final build from the 10-piece brief: Marcellus look, her story and line, online-only classes, policies, health form, breathing tool, five topic pages |
| `version/v14-design-review` | 30 Dec | Nine-lens design review: mobile menu, contrast, smart quotes, tap targets, press feedback, simpler form, clearer signifiers |
| `version/v15-polish` | 30 Dec | Older-iPhone compatibility, zero accessibility issues, self-hosted fonts (Lighthouse 100), pose illustrations, installable app with offline breathing tool |

## How to restore a version

**Quickest (no code):** in the GitHub repo go to **Settings → Pages**, change the branch from
`main` to the version you want (for example `version/v11-natasha-name`) and click **Save**.
The site switches in a minute or two at the same address. Switch back to `main` the same way.

**Permanently:** ask Claude to "restore v11 as the main version". That copies the old version
onto `main`, so future edits build on it.
