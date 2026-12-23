// Lints the <script> of index.html with ESLint (the app stays a single file with no build step).
import { ESLint } from "eslint";
import globals from "globals";
import fs from "fs";
const html = fs.readFileSync(new URL("../index.html", import.meta.url), "utf8");
const code = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const eslint = new ESLint({
  overrideConfigFile: true,
  overrideConfig: {
    languageOptions: { ecmaVersion: 2022, sourceType: "script", globals: { ...globals.browser } },
    rules: {
      "no-unused-vars": ["warn", { args: "none", caughtErrors: "none", varsIgnorePattern: "^_" }],
      "no-undef": "error", "no-redeclare": "error", "no-dupe-keys": "error",
      "no-unreachable": "warn", "no-constant-condition": "warn", "no-self-assign": "warn", eqeqeq: ["warn", "smart"]
    }
  }
});
const [res] = await eslint.lintText(code, { filePath: "index.script.js" });
const fmt = await eslint.loadFormatter("stylish");
const out = fmt.format([res]);
console.log(out || "ESLint: no problems.");
process.exit(res.errorCount ? 1 : 0);
