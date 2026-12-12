// Sends drafts to your phone and reads your Post / Skip taps.
const api = async (token, method, body) => {
  const isForm = body instanceof FormData;
  const res = await fetch(`https://api.telegram.org/bot${token}/${method}`, {
    method: "POST",
    headers: isForm ? undefined : { "Content-Type": "application/json" },
    body: isForm ? body : JSON.stringify(body ?? {}),
  });
  const data = await res.json();
  if (!data.ok) throw new Error(`Telegram ${method} failed: ${data.description}`);
  return data.result;
};

export async function sendDraft({ token, chatId }, draft, jpg, manual = false) {
  const form = new FormData();
  form.append("chat_id", chatId);
  form.append("photo", new Blob([jpg], { type: "image/jpeg" }), `${draft.id}.jpg`);
  form.append(
    "caption",
    `New draft from ${draft.source}\n\n${draft.caption}`.slice(0, 1020)
  );
  form.append(
    "reply_markup",
    JSON.stringify({
      inline_keyboard: [
        [
          { text: manual ? "✅ Send me the files" : "✅ Post to Instagram", callback_data: `post:${draft.id}` },
          { text: "❌ Skip", callback_data: `skip:${draft.id}` },
        ],
        [{ text: "Read the source", url: draft.link }],
      ],
    })
  );
  const msg = await api(token, "sendPhoto", form);
  return msg.message_id;
}

export const getUpdates = (token, offset) =>
  api(token, "getUpdates", { offset, timeout: 0, allowed_updates: ["callback_query"] });

export const answerCallback = (token, id, text) =>
  api(token, "answerCallbackQuery", { callback_query_id: id, text }).catch(() => {});

export const clearButtons = (token, chatId, messageId, keepLink) =>
  api(token, "editMessageReplyMarkup", {
    chat_id: chatId,
    message_id: messageId,
    reply_markup: keepLink ? { inline_keyboard: [[{ text: "Read the source", url: keepLink }]] } : { inline_keyboard: [] },
  }).catch(() => {});

export const sendMessage = (token, chatId, text, replyTo) =>
  api(token, "sendMessage", { chat_id: chatId, text, reply_to_message_id: replyTo, disable_web_page_preview: true }).catch((e) =>
    console.warn(e.message)
  );

export async function sendDocument(token, chatId, bytes, filename, caption, replyTo) {
  const form = new FormData();
  form.append("chat_id", chatId);
  form.append("document", new Blob([bytes], { type: "image/jpeg" }), filename);
  if (caption) form.append("caption", caption);
  if (replyTo) form.append("reply_to_message_id", String(replyTo));
  return api(token, "sendDocument", form);
}

const escapeHtml = (t) => t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

// The caption in a code block, so one tap copies all of it.
export const sendCaption = (token, chatId, caption) =>
  api(token, "sendMessage", {
    chat_id: chatId,
    text: `<b>Caption (tap to copy):</b>\n<pre>${escapeHtml(caption)}</pre>`,
    parse_mode: "HTML",
    disable_web_page_preview: true,
  });
