// The bot's memory, saved to state.json and committed back to the repo after each run.
import fs from "node:fs";
import path from "node:path";
import { ROOT } from "./paths.js";

const FILE = path.join(ROOT, "state.json");
const DAY = 24 * 60 * 60 * 1000;

export function loadState() {
  let s = {};
  if (fs.existsSync(FILE)) s = JSON.parse(fs.readFileSync(FILE, "utf8"));
  s.seen ??= {}; // storyId -> first seen (ms)
  s.drafts ??= {}; // draftId -> draft record
  s.draftLog ??= []; // timestamps of drafts created (for the daily cap)
  s.telegramOffset ??= 0;
  s.reels ??= {}; // reelId -> { status: pending | approved | posted | later, ... } (kept for good, so a Reel is never posted twice)
  // Forget old stories and finished drafts after a week.
  const weekAgo = Date.now() - 7 * DAY;
  for (const [k, t] of Object.entries(s.seen)) if (t < weekAgo) delete s.seen[k];
  for (const [k, d] of Object.entries(s.drafts)) if (d.status !== "pending" && d.createdAt < weekAgo) delete s.drafts[k];
  s.draftLog = s.draftLog.filter((t) => t > Date.now() - DAY);
  return s;
}

export function saveState(s) {
  fs.writeFileSync(FILE, JSON.stringify(s, null, 2) + "\n");
}
