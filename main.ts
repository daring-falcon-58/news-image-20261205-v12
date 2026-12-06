import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

// news-image-20261205 v12: copy the rendered front page to the output dir.
// The image is drawn by draw_image.py (Python 3 + Pillow, deterministic);
// this entrypoint only copies the verified bytes, after a JPEG magic check.
const root = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(root, "out");
mkdirSync(outDir, { recursive: true });

const src = join(root, "entry.png");
const buf = readFileSync(src);
if (buf[0] !== 0xff || buf[1] !== 0xd8 || buf[2] !== 0xff) {
  throw new Error("entry.png is not a JPEG (bad magic bytes)");
}
copyFileSync(src, join(outDir, "entry.png"));
