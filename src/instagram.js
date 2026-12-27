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

async function waitForContainer(containerId, token, tries = 60) {
  for (let i = 0; i < tries; i++) {
    const { status_code } = await call("GET", `/${containerId}`, { fields: "status_code", access_token: token });
    if (status_code === "FINISHED") return;
    if (status_code === "ERROR" || status_code === "EXPIRED") throw new Error(`Container ${status_code}`);
    await sleep(5000);
  }
  throw new Error("Instagram took too long to process the video.");
}

// Publishes a Reel by uploading the MP4 bytes straight to Instagram (resumable upload),
// so the video never needs a public link.
export async function publishReel({ userId, token }, mp4Bytes, caption) {
  const { id: containerId, uri } = await call("POST", `/${userId}/media`, {
    media_type: "REELS",
    upload_type: "resumable",
    share_to_feed: "true",
    caption,
    access_token: token,
  });
  const uploadUrl = uri || `https://rupload.facebook.com/ig-api-upload/${SETTINGS.igApiVersion}/${containerId}`;
  const up = await fetch(uploadUrl, {
    method: "POST",
    headers: { Authorization: `OAuth ${token}`, offset: "0", file_size: String(mp4Bytes.length) },
    body: mp4Bytes,
  });
  const upData = await up.json().catch(() => ({}));
  if (!up.ok || upData.error) throw new Error(`Reel upload failed: ${upData.error?.message ?? up.status}`);
  await waitForContainer(containerId, token);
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
