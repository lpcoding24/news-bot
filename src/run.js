// One bot run: handle your Telegram taps, tidy up old drafts, then look for new stories.
import fs from "node:fs";
import path from "node:path";
import { SETTINGS, requireEnv } from "./config.js";
import { DRAFTS_DIR } from "./paths.js";
import { loadState, saveState } from "./state.js";
import { fetchNewStories } from "./feeds.js";
import { writePosts, buildCaption } from "./ai.js";
import { renderPost } from "./render.js";
import * as tg from "./telegram.js";
import { publishImage } from "./instagram.js";

const HOUR = 60 * 60 * 1000;

function imageUrlFor(file) {
  const repo = process.env.GITHUB_REPOSITORY; // owner/name, set by GitHub Actions
  const branch = process.env.GITHUB_REF_NAME || "main";
  if (!repo) throw new Error("GITHUB_REPOSITORY is not set (run this in GitHub Actions or set it yourself).");
  return `https://raw.githubusercontent.com/${repo}/${branch}/drafts/${file}`;
}

function removeImage(draft) {
  const p = path.join(DRAFTS_DIR, `${draft.id}.jpg`);
  if (fs.existsSync(p)) fs.unlinkSync(p);
}

async function handleApprovals(state, env) {
  const tgEnv = { token: env.TELEGRAM_BOT_TOKEN, chatId: env.TELEGRAM_CHAT_ID };
  const updates = await tg.getUpdates(tgEnv.token, state.telegramOffset + 1);
  for (const u of updates) {
    state.telegramOffset = Math.max(state.telegramOffset, u.update_id);
    const cq = u.callback_query;
    if (!cq?.data) continue;
    // Only you can approve: ignore taps from any other chat.
    if (String(cq.message?.chat?.id) !== String(tgEnv.chatId)) continue;
    const [action, id] = cq.data.split(":");
    if (action === "rpost" || action === "rlater") {
      await handleReelTap(state, tgEnv, cq, action, id, env.manual);
      continue;
    }
    const draft = state.drafts[id];
    if (!draft || draft.status !== "pending") {
      await tg.answerCallback(tgEnv.token, cq.id, "This draft has already been handled or has expired.");
      continue;
    }
    if (action === "skip") {
      draft.status = "skipped";
      removeImage(draft);
      await tg.answerCallback(tgEnv.token, cq.id, "Skipped");
      await tg.clearButtons(tgEnv.token, tgEnv.chatId, draft.messageId, draft.link);
      continue;
    }
    if (action === "post" && env.manual) {
      // Manual mode (no Instagram keys yet): send the full-quality image and the caption to copy.
      const file = path.join(DRAFTS_DIR, `${draft.id}.jpg`);
      if (!fs.existsSync(file)) {
        await tg.answerCallback(tgEnv.token, cq.id, "The image for this draft is missing.");
        continue;
      }
      await tg.answerCallback(tgEnv.token, cq.id, "Sending the image and caption…");
      try {
        await tg.sendDocument(tgEnv.token, tgEnv.chatId, fs.readFileSync(file), `successbehindit-${draft.id}.jpg`,
          "📲 Full-quality image. Save it, then post it on Instagram.", draft.messageId);
        await tg.sendCaption(tgEnv.token, tgEnv.chatId, draft.caption);
        draft.status = "sent";
        draft.postedAt = Date.now();
        removeImage(draft);
        await tg.clearButtons(tgEnv.token, tgEnv.chatId, draft.messageId, draft.link);
      } catch (err) {
        console.error(err);
        await tg.sendMessage(tgEnv.token, tgEnv.chatId, `⚠️ Couldn't send this one: ${err.message}\nTap the button again to retry.`, draft.messageId);
      }
      continue;
    }
    if (action === "post") {
      await tg.answerCallback(tgEnv.token, cq.id, "Posting to Instagram…");
      try {
        const permalink = await publishImage({ userId: env.IG_USER_ID, token: env.IG_ACCESS_TOKEN }, draft.imageUrl, draft.caption);
        draft.status = "posted";
        draft.postedAt = Date.now();
        draft.permalink = permalink;
        removeImage(draft);
        await tg.clearButtons(tgEnv.token, tgEnv.chatId, draft.messageId, draft.link);
        await tg.sendMessage(tgEnv.token, tgEnv.chatId, `✅ Posted: ${permalink}`, draft.messageId);
      } catch (err) {
        console.error(err);
        await tg.sendMessage(tgEnv.token, tgEnv.chatId, `⚠️ Couldn't post this one: ${err.message}\nTap Post again to retry.`, draft.messageId);
      }
    }
  }
}

// Reel taps only change the Reel's status; the Reels workflow renders and posts at 8pm.
async function handleReelTap(state, tgEnv, cq, action, id, manual) {
  const reel = state.reels[id];
  if (!reel || reel.status !== "pending") {
    await tg.answerCallback(tgEnv.token, cq.id, "This Reel has already been handled.");
    return;
  }
  if (action === "rpost") {
    reel.status = "approved";
    reel.approvedAt = Date.now();
    await tg.answerCallback(tgEnv.token, cq.id, manual ? "Approved. I'll send you the file at 8pm." : "Approved. It posts at 8pm.");
    await tg.clearButtons(tgEnv.token, tgEnv.chatId, reel.messageId);
    await tg.sendMessage(tgEnv.token, tgEnv.chatId, manual ? "👍 You'll get the video file at 8pm." : "👍 Scheduled for 8pm tonight.", reel.messageId);
  } else {
    reel.status = "later";
    await tg.answerCallback(tgEnv.token, cq.id, "OK, I'll send it again tomorrow.");
    await tg.clearButtons(tgEnv.token, tgEnv.chatId, reel.messageId);
  }
}

async function expireOld(state, env) {
  const cutoff = Date.now() - SETTINGS.draftExpiryHours * HOUR;
  for (const d of Object.values(state.drafts)) {
    if (d.status === "pending" && d.createdAt < cutoff) {
      d.status = "expired";
      removeImage(d);
      await tg.clearButtons(env.TELEGRAM_BOT_TOKEN, env.TELEGRAM_CHAT_ID, d.messageId, d.link);
    }
  }
}

function inQuietHours() {
  if (process.env.IGNORE_QUIET_HOURS === "1") return false;
  const hour = Number(new Intl.DateTimeFormat("en-GB", { hour: "numeric", hourCycle: "h23", timeZone: SETTINGS.timeZone }).format(new Date()));
  const { quietHoursStart: s, quietHoursEnd: e } = SETTINGS;
  return s > e ? hour >= s || hour < e : hour >= s && hour < e;
}

async function makeDrafts(state, env) {
  const room = Math.min(SETTINGS.maxDraftsPerRun, SETTINGS.maxDraftsPerDay - state.draftLog.length);
  if (room <= 0) return console.log("Daily draft limit reached.");
  if (inQuietHours()) return console.log("Quiet hours: no new drafts.");

  const { fresh, all } = await fetchNewStories(state.seen);
  for (const s of all) state.seen[s.id] = Date.now();
  if (!fresh.length) return console.log("No new stories.");
  console.log(`${fresh.length} new stories; asking Claude to pick up to ${room}.`);

  const posts = await writePosts(fresh.slice(0, 25), room, env.ANTHROPIC_API_KEY);
  if (!posts.length) return console.log("Nothing worth posting this time.");

  fs.mkdirSync(DRAFTS_DIR, { recursive: true });
  for (const p of posts) {
    const id = `${new Date().toISOString().slice(0, 10).replace(/-/g, "")}-${p.story.id.slice(0, 6)}`;
    const jpg = await renderPost({ ...p, source: p.story.source });
    fs.writeFileSync(path.join(DRAFTS_DIR, `${id}.jpg`), jpg);
    const draft = {
      id,
      status: "pending",
      createdAt: Date.now(),
      source: p.story.source,
      link: p.story.link,
      storyTitle: p.story.title,
      headline: p.headline,
      caption: buildCaption(p),
      imageUrl: imageUrlFor(`${id}.jpg`),
    };
    draft.messageId = await tg.sendDraft({ token: env.TELEGRAM_BOT_TOKEN, chatId: env.TELEGRAM_CHAT_ID }, draft, jpg, env.manual);
    state.drafts[id] = draft;
    state.draftLog.push(Date.now());
    console.log(`Draft sent: ${p.headline}`);
  }
}

async function main() {
  const env = requireEnv("ANTHROPIC_API_KEY", "TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID");
  env.IG_USER_ID = process.env.IG_USER_ID;
  env.IG_ACCESS_TOKEN = process.env.IG_ACCESS_TOKEN;
  // Without Instagram keys the bot runs in manual mode: you post the image yourself.
  env.manual = !env.IG_USER_ID || !env.IG_ACCESS_TOKEN;
  console.log(env.manual ? "Manual mode: no Instagram keys, so approved drafts are sent to you to post." : "Auto mode: approved drafts post to Instagram.");
  const state = loadState();
  try {
    await handleApprovals(state, env);
    await expireOld(state, env);
    await makeDrafts(state, env);
  } finally {
    saveState(state); // always save, so taps and seen stories are never processed twice
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
