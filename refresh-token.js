// Prints a refreshed long-lived Instagram token (used by the monthly workflow). Prints only the token.
import { requireEnv } from "./config.js";
import { refreshToken } from "./instagram.js";

const { IG_ACCESS_TOKEN } = requireEnv("IG_ACCESS_TOKEN");
refreshToken(IG_ACCESS_TOKEN)
  .then((t) => process.stdout.write(t))
  .catch((err) => {
    console.error(err.message);
    process.exit(1);
  });
