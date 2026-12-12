// Everything you might want to tweak lives here.

// To change feeds without editing code, set a FEEDS_JSON variable, e.g.
// [{"name":"BBC","url":"https://feeds.bbci.co.uk/news/business/rss.xml"}]
export const FEEDS = process.env.FEEDS_JSON
  ? JSON.parse(process.env.FEEDS_JSON)
  : [
      { name: "BBC", url: "https://feeds.bbci.co.uk/news/business/rss.xml" },
      { name: "The Guardian", url: "https://www.theguardian.com/uk/business/rss" },
      { name: "CNBC", url: "https://www.cnbc.com/id/10001147/device/rss/rss.html" },
      { name: "Sky News", url: "https://feeds.skynews.com/feeds/rss/business.xml" },
    ];

export const SETTINGS = {
  // Only consider stories published in the last N hours.
  maxStoryAgeHours: 12,
  // Most drafts sent to you per run, and per rolling 24 hours.
  maxDraftsPerRun: 2,
  maxDraftsPerDay: 6,
  // Unanswered drafts are thrown away after this long (news goes stale).
  draftExpiryHours: 12,
  // No new drafts outside these UK hours, so your phone stays quiet at night.
  quietHoursStart: 22, // 10pm
  quietHoursEnd: 7, // 7am
  timeZone: "Europe/London",
  // Claude model used to pick stories and write posts.
  model: process.env.CLAUDE_MODEL || "claude-haiku-5-5",
  // Instagram Graph API version.
  igApiVersion: process.env.IG_API_VERSION || "v25.0",
  // Branding on the image.
  brand: "SUCCESS BEHIND IT",
  handle: "successbehindit",
  accent: "#C6F432",
};

export function requireEnv(...names) {
  const missing = names.filter((n) => !process.env[n]);
  if (missing.length) {
    throw new Error(`Missing environment variables: ${missing.join(", ")}. Add them as GitHub Actions secrets (see README).`);
  }
  return Object.fromEntries(names.map((n) => [n, process.env[n]]));
}
