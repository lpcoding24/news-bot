// Pulls the latest stories from every RSS feed and keeps the new, recent ones.
import crypto from "node:crypto";
import Parser from "rss-parser";
import { FEEDS, SETTINGS } from "./config.js";

const parser = new Parser({
  timeout: 15000,
  headers: { "User-Agent": "Mozilla/5.0 (compatible; SuccessBehindItNewsBot/1.0)" },
});

export function storyId(item) {
  const key = item.guid || item.link || item.title;
  return crypto.createHash("sha1").update(String(key)).digest("hex").slice(0, 12);
}

export async function fetchNewStories(seen) {
  const cutoff = Date.now() - SETTINGS.maxStoryAgeHours * 60 * 60 * 1000;
  const stories = [];
  for (const feed of FEEDS) {
    try {
      const data = await parser.parseURL(feed.url);
      for (const item of data.items || []) {
        const id = storyId(item);
        const published = item.isoDate ? Date.parse(item.isoDate) : Date.now();
        if (seen[id] || published < cutoff || !item.title) continue;
        stories.push({
          id,
          source: feed.name,
          title: item.title.trim(),
          summary: (item.contentSnippet || item.content || "").replace(/\s+/g, " ").trim().slice(0, 600),
          link: item.link,
          published,
        });
      }
    } catch (err) {
      console.warn(`Feed failed (${feed.name}): ${err.message}`);
    }
  }
  // Newest first, and drop near-duplicate headlines across outlets.
  stories.sort((a, b) => b.published - a.published);
  const out = [];
  const norm = (t) => t.toLowerCase().replace(/[^a-z0-9 ]/g, "").split(" ").filter((w) => w.length > 3);
  for (const s of stories) {
    const words = new Set(norm(s.title));
    const dup = out.some((o) => {
      const ow = norm(o.title);
      const overlap = ow.filter((w) => words.has(w)).length;
      return overlap >= Math.min(4, Math.ceil(Math.min(words.size, ow.length) * 0.6));
    });
    if (!dup) out.push(s);
  }
  return { fresh: out, all: stories };
}
