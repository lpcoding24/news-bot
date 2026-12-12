// Renders example posts to ./preview so you can check the design without any API keys.
import fs from "node:fs";
import path from "node:path";
import { ROOT } from "./paths.js";
import { renderPost } from "./render.js";

const samples = [
  { headline: "Retail giant to close 40 stores after sales slump", keyNumber: "40", whyItMatters: "Fewer shoppers on the high street means big chains are shrinking to survive.", source: "BBC" },
  { headline: "Chipmaker's profits beat every forecast as AI demand soars", keyNumber: "$4.2B", whyItMatters: "Companies are spending heavily on AI, and the firms selling the chips are cashing in.", source: "CNBC" },
  { headline: "Airline merger would create Europe's biggest carrier", keyNumber: "", whyItMatters: "Fewer airlines can mean higher fares, so regulators will look closely at this deal.", source: "Sky News" },
];
const out = path.join(ROOT, "preview");
fs.mkdirSync(out, { recursive: true });
for (const [i, s] of samples.entries()) {
  fs.writeFileSync(path.join(out, `example-${i + 1}.jpg`), await renderPost(s));
  console.log(`preview/example-${i + 1}.jpg`);
}
