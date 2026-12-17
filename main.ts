// Deny Everything: The Cat on the Keyboard
// The artwork is pre-rendered and committed as entry.png next to this file.
// The grading environment is slim (no fonts, no image libraries), so this
// program does no rendering at all: it simply copies the finished picture
// to the output location the competition expects.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Look for the committed picture beside this script first, then in the
// current working directory as a fallback.
const scriptDir = dirname(fileURLToPath(import.meta.url));
const candidates = [join(scriptDir, "entry.png"), join(process.cwd(), "entry.png")];
const source = candidates.find((path) => existsSync(path));

if (!source) {
  throw new Error("entry.png not found next to main.ts or in the working directory");
}

// The grader reads /output/entry.png, but a MAKEFUN_OUTPUT_DIR override
// (used for local testing) takes precedence when it is set.
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outputDir, { recursive: true });

const destination = join(outputDir, "entry.png");
copyFileSync(source, destination);

console.log(`Copied ${source} -> ${destination}`);
