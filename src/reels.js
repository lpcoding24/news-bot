// Daily Reels: `node src/reels.js prepare` (afternoon) renders the next Reel in reels/queue.json and sends it
// to Telegram; `node src/reels.js post` (8pm) renders it again and posts it if you tapped Post.
// Taps are read by the news bot (src/run.js), which runs every 15 minutes.
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { SETTINGS, requireEnv } from "./config.js";
import { ROOT } from "./paths.js";
import { loadState, saveState } from "./state.js";
import * as tg from "./telegram.js";
import { publishReel } from "./instagram.js";

const REELS_DIR = path.join(ROOT, "reels");

const todayUK = () => new Intl.DateTimeFormat("en-CA", { timeZone: SETTINGS.timeZone }).format(new Date()); // YYYY-MM-DD

function loadQueue() {
  return JSON.parse(fs.readFileSync(path.join(REELS_DIR, "queue.json"), "utf8")).items;
}

function render(item) {
  const out = fs.mkdtempSync(path.join(os.tmpdir(), `reel-${item.id}-`));
  const spec = path.join(REELS_DIR, "specs", item.spec);
  const r = spawnSync("python3", [path.join(REELS_DIR, "reel.py"), spec, out], { stdio: "inherit" });
  if (r.status !== 0) throw new Error(`Rendering ${item.id} failed`);
  const mp4 = fs.readdirSync(out).find((f) => f.startsWith("reel-") && f.endsWith(".mp4"));
  if (!mp4) throw new Error(`No video was made for ${item.id}`);
  return fs.readFileSync(path.join(out, mp4));
}

async function prepare(state, env) {
  const tgEnv = { token: env.TELEGRAM_BOT_TOKEN, chatId: env.TELEGRAM_CHAT_ID };
  const waiting = Object.values(state.reels).find((r) => r.status === "pending" || r.status === "approved");
  if (waiting) {
    await tg.sendMessage(tgEnv.token, tgEnv.chatId, `⏳ Yesterday's Reel (${waiting.id}) is still waiting. Tap ✅ on it and it posts at 8pm.`, waiting.messageId);
    return console.log(`Reel ${waiting.id} still waiting; not sending a new one.`);
  }
  const today = todayUK();
  const done = new Set(Object.entries(state.reels).filter(([, r]) => r.status !== "later").map(([id]) => id));
  const item = loadQueue().find((it) => it.notBefore <= today && !done.has(it.id));
  if (!item) {
    const left = loadQueue().filter((it) => !done.has(it.id)).length;
    if (!left) await tg.sendMessage(tgEnv.token, tgEnv.chatId, "📭 The Reel queue is empty. Ask Claude for the next batch.");
    return console.log(left ? "No Reel due today." : "Reel queue is empty.");
  }
  console.log(`Rendering ${item.id}…`);
  const mp4 = render(item);
  const messageId = await tg.sendReel(tgEnv, item, mp4, env.manual);
  state.reels[item.id] = { id: item.id, status: "pending", sentAt: Date.now(), messageId };
  console.log(`Sent ${item.id} for approval.`);
}

async function post(state, env) {
  const tgEnv = { token: env.TELEGRAM_BOT_TOKEN, chatId: env.TELEGRAM_CHAT_ID };
  const reel = Object.values(state.reels).find((r) => r.status === "approved");
  if (!reel) return console.log("No approved Reel to post.");
  const item = loadQueue().find((it) => it.id === reel.id);
  if (!item) throw new Error(`${reel.id} is no longer in reels/queue.json`);
  const mp4 = render(item);
  try {
    if (env.manual) {
      await tg.sendVideoFile(tgEnv.token, tgEnv.chatId, mp4, `successbehindit-${item.id}.mp4`, "📲 Tonight's Reel. Post it as a Reel, then paste the caption below.", reel.messageId);
      await tg.sendCaption(tgEnv.token, tgEnv.chatId, item.caption);
      reel.status = "sent";
    } else {
      const permalink = await publishReel({ userId: env.IG_USER_ID, token: env.IG_ACCESS_TOKEN }, mp4, item.caption);
      reel.status = "posted";
      reel.permalink = permalink;
      await tg.sendMessage(tgEnv.token, tgEnv.chatId, `✅ Reel posted: ${permalink}\nReply to comments for the next 30 minutes 💬`, reel.messageId);
    }
    reel.postedAt = Date.now();
  } catch (err) {
    console.error(err);
    await tg.sendMessage(tgEnv.token, tgEnv.chatId, `⚠️ Couldn't post the Reel: ${err.message}\nI'll try again in an hour.`, reel.messageId);
    throw err;
  }
}

async function main() {
  const mode = process.argv[2];
  if (!["prepare", "post"].includes(mode)) throw new Error("Usage: node src/reels.js prepare|post");
  const env = requireEnv("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID");
  env.IG_USER_ID = process.env.IG_USER_ID;
  env.IG_ACCESS_TOKEN = process.env.IG_ACCESS_TOKEN;
  env.manual = !env.IG_USER_ID || !env.IG_ACCESS_TOKEN;
  const state = loadState();
  try {
    if (mode === "prepare") await prepare(state, env);
    else await post(state, env);
  } finally {
    saveState(state);
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
