// Asks Claude to pick the best stories and write each post in the page's style.
import Anthropic from "@anthropic-ai/sdk";
import { SETTINGS } from "./config.js";

const SYSTEM = `You write posts for "Success Behind It" (@${SETTINGS.handle}), an Instagram page about business stories, money facts and business news, explained simply for a general audience.

Your job: from a list of fresh news stories, choose the ones genuinely worth posting, and write each post.

Choose stories about: big company moves, deals and takeovers, surprising earnings or numbers, famous brands, founders and billionaires, major launches, big layoffs or closures, market-moving events people will talk about.
Skip: party politics, crime, deaths and tragedies, personal finance advice, stock tips or predictions, small or local stories, live blogs, opinion pieces, anything vague or unconfirmed.
If several stories cover the same event, choose at most one of them.
Skip stories that are mainly about party politics, war or the military, crime, scandals or allegations about a named person, or health and medical treatment. Prefer stories about companies, money, deals, launches, earnings, jobs and prices that most people can relate to.
Never ask a question that invites people to take a political side. Ask about the reader's own habits, opinions on products or brands, or predictions instead.
It is fine to choose nothing.

Rules for writing:
- Use only facts stated in the story's title and summary. Never add numbers, names or details that are not there.
- Write in your own words. Never copy a sentence or headline from the source.
- No emojis in headline, keyNumber or whyItMatters (they go on an image).
- Plain, punchy, British English spelling.`;

const TOOL = {
  name: "submit_posts",
  description: "Submit the chosen stories as Instagram posts. Submit an empty list if nothing is worth posting.",
  input_schema: {
    type: "object",
    properties: {
      posts: {
        type: "array",
        items: {
          type: "object",
          properties: {
            storyId: { type: "string", description: "The id of the story this post is based on." },
            headline: { type: "string", description: "Image headline, max 70 characters. A hook that makes people stop scrolling." },
            keyNumber: { type: "string", description: "The single most striking number from the story, as shown on the image, max 7 characters (e.g. $4.2B, 30%, 1,200). Empty string if the story has no strong number." },
            whyItMatters: { type: "string", description: "One or two short sentences for the image explaining why it matters, max 140 characters." },
            captionHook: { type: "string", description: "First line of the caption, max 90 characters, may end with one relevant emoji." },
            captionBody: { type: "string", description: "2-3 sentences explaining the story simply." },
            question: { type: "string", description: "A short question to get comments, ending with ' 👇'." },
            hashtags: { type: "array", items: { type: "string" }, description: "3 to 4 relevant hashtags without the # sign. Do not include 'success'." },
          },
          required: ["storyId", "headline", "keyNumber", "whyItMatters", "captionHook", "captionBody", "question", "hashtags"],
        },
      },
    },
    required: ["posts"],
  },
};

export async function writePosts(stories, maxPosts, apiKey) {
  const client = new Anthropic({ apiKey });
  const list = stories
    .map((s) => `id: ${s.id}\nsource: ${s.source}\ntitle: ${s.title}\nsummary: ${s.summary || "(none)"}`)
    .join("\n\n---\n\n");
  const res = await client.messages.create({
    model: SETTINGS.model,
    max_tokens: 2000,
    system: SYSTEM,
    tools: [TOOL],
    tool_choice: { type: "tool", name: TOOL.name },
    messages: [{ role: "user", content: `Choose at most ${maxPosts} of these stories and write the posts.\n\n${list}` }],
  });
  const block = res.content.find((b) => b.type === "tool_use");
  const posts = block?.input?.posts ?? [];
  const byId = new Map(stories.map((s) => [s.id, s]));
  return posts
    .filter((p) => byId.has(p.storyId))
    .slice(0, maxPosts)
    .map((p) => ({ ...p, story: byId.get(p.storyId) }));
}

export function buildCaption(post) {
  // Up to 3 story tags from Claude, then the two page tags, with no duplicates.
  const fixed = ["businessnews", "success"];
  const own = [...new Set((post.hashtags || []).map((t) => t.replace(/^#/, "").replace(/\s+/g, "").toLowerCase()))]
    .filter((t) => t && !fixed.includes(t))
    .slice(0, 3);
  const tags = [...own, ...fixed].map((t) => `#${t}`).join(" ");
  return [
    post.captionHook.trim(),
    post.captionBody.trim(),
    post.question.trim(),
    `Follow @${SETTINGS.handle} for business news made simple.`,
    `Source: ${post.story.source}`,
    tags,
  ].join("\n\n");
}
