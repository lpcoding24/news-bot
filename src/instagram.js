// Publishes an image post through the Instagram API (Instagram Login, graph.instagram.com).
import { SETTINGS } from "./config.js";

const base = () => `https://graph.instagram.com/${SETTINGS.igApiVersion}`;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function call(method, pathname, params) {
  const url = new URL(base() + pathname);
  const opts = { method };
  if (method === "GET") for (const [k, v] of Object.entries(params)) url.searchParams.set(k, v);
  else opts.body = new URLSearchParams(params);
  const res = await fetch(url, opts);
  const data = await res.json();
  if (data.error) throw new Error(`Instagram API: ${data.error.message}`);
  return data;
}

export async function publishImage({ userId, token }, imageUrl, caption) {
  // 1. Create a media container (Instagram downloads the JPEG from imageUrl).
  const { id: containerId } = await call("POST", `/${userId}/media`, { image_url: imageUrl, caption, access_token: token });
  // 2. Wait until Instagram has processed it.
  for (let i = 0; i < 20; i++) {
    const { status_code } = await call("GET", `/${containerId}`, { fields: "status_code", access_token: token });
    if (status_code === "FINISHED") break;
    if (status_code === "ERROR" || status_code === "EXPIRED") throw new Error(`Container ${status_code}`);
    await sleep(3000);
  }
  // 3. Publish.
  const { id: mediaId } = await call("POST", `/${userId}/media_publish`, { creation_id: containerId, access_token: token });
  try {
    const { permalink } = await call("GET", `/${mediaId}`, { fields: "permalink", access_token: token });
    return permalink;
  } catch {
    return `https://www.instagram.com/${SETTINGS.handle}/`;
  }
}

export async function refreshToken(token) {
  const url = `https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token=${encodeURIComponent(token)}`;
  const data = await (await fetch(url)).json();
  if (data.error || !data.access_token) throw new Error(`Token refresh failed: ${data.error?.message ?? "no token returned"}`);
  return data.access_token;
}
