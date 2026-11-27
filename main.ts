// news-image-20261127: "Sum up 27 November's world news in one image".
// The front page is drawn in the repository as entry.png; this program
// only copies it to /output/entry.png, so both runs write byte-identical
// output and the program needs no network.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoDir = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(repoDir, "entry.png"), join(outDir, "entry.png"));
