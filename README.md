# Success Behind It: news bot

Turns the latest business news into branded Instagram posts for **@successbehindit**, and only posts after you tap **Post** in Telegram.

**How it works (every 15 minutes, on GitHub Actions):**

1. Checks your Telegram for **Post** / **Skip** taps on earlier drafts. Approved drafts go straight to Instagram.
2. Reads the business feeds from BBC, The Guardian, CNBC and Sky News.
3. Claude picks the best new stories (at most 2 per run and 6 per day) and writes a headline, key number, "why it matters" line and a full caption in your page's style.
4. Each post is drawn as a 1080×1350 image in your brand style and sent to your Telegram with **✅ Post** / **❌ Skip** buttons.

Drafts you don't answer within 12 hours expire, because news goes stale. No new drafts are made between 10pm and 7am UK time.

**What it costs:**
- **GitHub Actions:** free for public repos.
- **Telegram:** free.
- **Instagram API:** free.
- **Claude API:** a few pence a day with the default model.

---

## Setup (about 30 minutes, one time only)

### 1. Create the GitHub repo

1. Go to github.com → **New repository**, name it e.g. `news-bot`, and set it to **Public**. Instagram has to download each image from a public link; your keys stay private as secrets.
2. Upload every file from this folder, including the hidden `.github` folder, `state.json` and `drafts/.gitkeep`. The easiest way is GitHub Desktop or `git push`. If you use the web uploader, drag the whole folder in.
3. In the repo, go to **Settings → Actions → General → Workflow permissions** and choose **Read and write permissions**, then save. The bot needs this to save its memory (`state.json`) and draft images.

All the keys below go in **Settings → Secrets and variables → Actions → New repository secret**, using the exact names shown.

### 2. Claude API key → `ANTHROPIC_API_KEY`

1. Sign in at console.anthropic.com, add a little credit under **Billing**, then create a key under **API keys**.
2. Save it as the secret `ANTHROPIC_API_KEY`.

### 3. Telegram bot → `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`

1. In Telegram, message **@BotFather**, send `/newbot` and follow the steps. It gives you a token like `123456:ABC...`. Save it as `TELEGRAM_BOT_TOKEN`.
2. Open your new bot in Telegram and send it any message (e.g. "hi").
3. In a browser, open `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates`. Find `"chat":{"id": 123456789` and save that number as `TELEGRAM_CHAT_ID`. Only taps from this chat can approve posts.

### 4. Instagram API → `IG_ACCESS_TOKEN` and `IG_USER_ID`

@successbehindit must be a professional (Creator) account, which it already is.

1. Go to developers.facebook.com → **My Apps → Create app**. Choose the use case for managing messaging and content on Instagram (Instagram API with Instagram Login).
2. In the app, open **API setup with Instagram login** → **Generate access tokens** → **Add account**, log in as @successbehindit, and allow the permissions. The bot needs `instagram_business_basic` and `instagram_business_content_publish`.
3. Copy the token it shows and save it as `IG_ACCESS_TOKEN`.
4. In a browser, open `https://graph.instagram.com/v25.0/me?fields=user_id,username&access_token=<YOUR_TOKEN>` and save the `user_id` number as `IG_USER_ID`.

You can leave the app in development mode. Because it only posts to your own account, and you're the app's admin, it doesn't need Meta's App Review.

### 5. Automatic token refresh → `GH_PAT` (recommended)

Instagram tokens expire after 60 days. The **Refresh Instagram token** workflow renews yours on the 1st of each month, but it needs permission to update the secret:

1. Go to GitHub → your profile → **Settings → Developer settings → Fine-grained tokens → Generate new token**.
2. Give it access to **only this repo**, with the **Secrets: Read and write** permission.
3. Save it as the secret `GH_PAT`.

If you skip this step, you'll need to repeat step 4 every ~50 days.

### 6. Turn it on and test

1. Go to the repo's **Actions** tab and enable workflows if asked.
2. Open **News bot → Run workflow**. Within a minute or two you should get drafts in Telegram, unless it's quiet hours or no big stories are new.
3. Tap **✅ Post** on one. The bot posts it on its next run (within about 15 minutes) and replies with the Instagram link.

---

## Daily Reels

Every afternoon the bot also makes one animated Reel from `reels/queue.json` and sends it to your Telegram as a playable video.

- **2pm:** the next Reel whose date has arrived is rendered (about 20 seconds on GitHub) and sent with **✅ Post at 8pm** / **⏭ Not today**.
- **8pm:** if you tapped ✅, it posts as a Reel with its caption and the bot replies with the link. Without Instagram keys it sends you the video file and caption to post yourself.
- **No tap:** nothing posts. The next afternoon you get a reminder instead of a new Reel, so nothing is skipped.
- **⏭ Not today:** the same Reel comes back the next afternoon.

To add Reels, ask Claude for the next fact-checked batch: each one is a spec file in `reels/specs/` plus an entry at the end of `reels/queue.json` (`notBefore` is the earliest date it can go out). To run it by hand: **Actions → Daily Reel → Run workflow** and pick `prepare` or `post`.

Times are UTC, so in British Summer Time the Reel arrives at 3pm and posts at 9pm. Change the two `cron` lines in `.github/workflows/reels.yml` if you want other times.

---

## Day to day

- **Approve or skip from your phone.** Posts go out on the next run after you tap, usually within 15 minutes. GitHub's timer can run a few minutes late at busy times.
- **Check every draft before you tap Post.** Claude only uses facts from the story, but you're the editor. Use the **Read the source** button if anything looks off.
- **Want a draft posted right away?** Tap **Post**, then go to **Actions → News bot → Run workflow**.

## Changing things

Everything is in `src/config.js`:

| Setting | Default | What it does |
|---|---|---|
| `FEEDS` | BBC, Guardian, CNBC, Sky | News sources |
| `maxDraftsPerRun` / `maxDraftsPerDay` | 2 / 6 | How many drafts you get |
| `draftExpiryHours` | 12 | When unanswered drafts are binned |
| `quietHoursStart` / `quietHoursEnd` | 22 / 7 | No new drafts overnight (UK time) |
| `model` | `claude-haiku-5-5` | Claude model; can also be set with a `CLAUDE_MODEL` variable |
| `accent` | `#C6F432` | Lime accent colour on the image |

The image design is in `src/render.js`, and Claude's writing rules are in `src/ai.js`.

To check the design on your own computer: run `npm install`, then `npm run preview`. The images appear in `preview/`.

## Troubleshooting

| Problem | Fix |
|---|---|
| No drafts arrive | Open **Actions → News bot →** the latest run and read the log. "Quiet hours", "Daily draft limit reached" and "Nothing worth posting" are all normal. |
| `Missing environment variables` | A secret is missing or misspelt; see the setup steps. |
| `Instagram API: ...` error in Telegram | Usually an expired token (redo step 4) or the repo isn't public (Instagram can't fetch the image). |
| Push fails in the "Save state" step | Workflow permissions aren't set to read and write (step 1.3). |

## Good to know

- The bot only sends Claude each story's headline and short summary. Claude writes in its own words, never copies the article, and every caption names the source. Feed images are never used, so every post is your own design. That keeps you clear of copyright problems and Instagram's penalties for reposted content.
- News feeds have their own terms of use. Using headlines as a tip-off and writing your own summary with credit is the usual approach, but check each outlet's RSS terms if you start making serious money from the page.
- Instagram allows up to 100 posts a day through the API, far more than this bot will ever use.
