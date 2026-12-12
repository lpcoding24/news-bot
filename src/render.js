// Draws the 1080x1350 post image in the Success Behind It style and returns a JPEG.
import fs from "node:fs";
import path from "node:path";
import satori from "satori";
import sharp from "sharp";
import { ROOT } from "./paths.js";
import { SETTINGS } from "./config.js";

const W = 1080;
const H = 1350;
const font = (pkg, file) => fs.readFileSync(path.join(ROOT, "node_modules", "@fontsource", pkg, "files", file));
let FONTS;
function fonts() {
  FONTS ??= [
    { name: "Inter", data: font("inter", "inter-latin-400-normal.woff"), weight: 400, style: "normal" },
    { name: "Inter", data: font("inter", "inter-latin-600-normal.woff"), weight: 600, style: "normal" },
    { name: "Space Grotesk", data: font("space-grotesk", "space-grotesk-latin-700-normal.woff"), weight: 700, style: "normal" },
  ];
  return FONTS;
}

const h = (type, style, ...children) => ({ type, props: { style, children: children.length === 1 ? children[0] : children } });
// The image fonts have no emoji, so strip anything outside normal text.
const clean = (t = "") => t.replace(/[\p{Extended_Pictographic}\u{FE0F}\u{200D}]/gu, "").replace(/\s+/g, " ").trim();

export async function renderPost({ headline, keyNumber, whyItMatters, source }) {
  headline = clean(headline);
  keyNumber = clean(keyNumber);
  whyItMatters = clean(whyItMatters);
  const accent = SETTINGS.accent;
  const headSize = headline.length > 56 ? 68 : 80;
  const numSize = keyNumber.length <= 4 ? 300 : keyNumber.length <= 6 ? 230 : 190;

  const tree = h(
    "div",
    // Satori adds padding outside width/height, so the inner box is the image size minus padding.
    { width: W - 128, height: H - 128, display: "flex", flexDirection: "column", padding: 64, backgroundColor: "#0E0E10", color: "#F5F5F0", fontFamily: "Inter" },
    h(
      "div",
      { display: "flex", justifyContent: "space-between", alignItems: "center" },
      h("div", { display: "flex", fontFamily: "Space Grotesk", fontWeight: 700, fontSize: 30, letterSpacing: 0.6 }, SETTINGS.brand),
      h("div", { display: "flex", backgroundColor: accent, color: "#0E0E10", fontWeight: 600, fontSize: 24, letterSpacing: 3, padding: "10px 20px", borderRadius: 999 }, "BUSINESS NEWS")
    ),
    h("div", { display: "flex", flexGrow: 1 }),
    ...(keyNumber
      ? [h("div", { display: "flex", fontFamily: "Space Grotesk", fontWeight: 700, fontSize: numSize, lineHeight: 0.9, letterSpacing: -numSize * 0.04, color: accent, marginBottom: 36 }, keyNumber)]
      : []),
    h("div", { display: "flex", fontFamily: "Space Grotesk", fontWeight: 700, fontSize: headSize, lineHeight: 1.06, letterSpacing: -1.5 }, headline),
    h("div", { display: "flex", width: 160, height: 8, borderRadius: 4, backgroundColor: accent, marginTop: 40 }),
    h("div", { display: "flex", fontSize: 38, lineHeight: 1.4, color: "#C9C9CF", marginTop: 36 }, whyItMatters),
    h("div", { display: "flex", flexGrow: 1 }),
    h(
      "div",
      { display: "flex", justifyContent: "space-between", alignItems: "center", fontSize: 26 },
      h("div", { display: "flex", color: "#8A8A92", fontSize: 24 }, `Source: ${source}`),
      h("div", { display: "flex", fontWeight: 600 }, `Follow @${SETTINGS.handle}`)
    )
  );

  const svg = await satori(tree, { width: W, height: H, fonts: fonts() });
  return sharp(Buffer.from(svg)).jpeg({ quality: 92, chromaSubsampling: "4:4:4" }).toBuffer();
}
