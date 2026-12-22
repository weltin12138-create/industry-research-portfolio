import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { pathToFileURL, fileURLToPath } from "node:url";
import { execFileSync } from "node:child_process";
import { marked } from "marked";
import { PDFDocument } from "pdf-lib";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const reportDir = path.join(root, "reports", "advanced-packaging-materials");
const outputDir = path.join(reportDir, "output");
const rootOutputDir = path.join(root, "output");
fs.mkdirSync(outputDir, { recursive: true });
fs.mkdirSync(rootOutputDir, { recursive: true });

const edgeCandidates = [
  "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
  "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
  "C:/Program Files/Google/Chrome/Application/chrome.exe"
];
const browser = edgeCandidates.find((candidate) => fs.existsSync(candidate));
if (!browser) {
  throw new Error("No Chromium browser found for PDF printing.");
}

const css = `
@page { size: A4; margin: 17mm 16mm 18mm; }
* { box-sizing: border-box; }
body { font-family: "Segoe UI", "Microsoft YaHei", Arial, sans-serif; color: #14213D; line-height: 1.62; font-size: 10.5pt; }
h1 { font-size: 24pt; line-height: 1.18; margin: 0 0 12pt; color: #14213D; }
h2 { font-size: 15.5pt; margin: 22pt 0 8pt; padding-bottom: 5pt; border-bottom: 2px solid #2A9D8F; color: #14213D; break-after: avoid; }
h3 { font-size: 12pt; margin: 15pt 0 6pt; color: #1F776E; break-after: avoid; }
p { margin: 0 0 8pt; text-align: justify; }
blockquote { margin: 10pt 0; padding: 8pt 12pt; border-left: 4px solid #E9C46A; background: #F8F4E5; color: #4A4F57; }
table { width: 100%; border-collapse: collapse; margin: 10pt 0 14pt; font-size: 8.2pt; page-break-inside: avoid; }
th { background: #14213D; color: white; font-weight: 650; text-align: left; }
th, td { border: 1px solid #D6DBE1; padding: 5pt 6pt; vertical-align: top; }
tr:nth-child(even) td { background: #F7F8FA; }
img { display: block; max-width: 100%; max-height: 165mm; margin: 9pt auto 4pt; }
em { color: #5F6B7A; }
code { font-family: Consolas, monospace; }
a { color: #1F776E; text-decoration: none; }
li { margin-bottom: 4pt; }
.page-break { page-break-before: always; }
`;

const files = [
  ["README.md", "advanced-packaging-materials-report-zh.pdf", "先进封装材料：工艺关键性、竞争位置与中国企业的规模化路径", "邵观奇"],
  ["README.en.md", "advanced-packaging-materials-report-en.pdf", "Advanced Packaging Materials: Process Criticality, Competitive Position and China's Path to Scale", "Guanqi Shao"]
];

for (const [input, output, title, author] of files) {
  const markdown = fs.readFileSync(path.join(reportDir, input), "utf8");
  const body = marked.parse(markdown, { gfm: true });
  const baseHref = pathToFileURL(reportDir + path.sep).href;
  const html = `<!doctype html><html><head><meta charset="utf-8"><base href="${baseHref}"><style>${css}</style></head><body>${body}</body></html>`;
  const tempHtml = path.join(os.tmpdir(), `${output}.html`);
  fs.writeFileSync(tempHtml, html);
  const target = path.join(outputDir, output);
  fs.rmSync(target, { force: true });
  const profileDir = fs.mkdtempSync(path.join(os.tmpdir(), "apm-pdf-profile-"));
  execFileSync(
    browser,
    [
      "--headless=new",
      "--disable-gpu",
      `--user-data-dir=${profileDir}`,
      "--no-pdf-header-footer",
      "--print-to-pdf-no-header",
      `--print-to-pdf=${target}`,
      pathToFileURL(tempHtml).href
    ],
    { stdio: "pipe", timeout: 120000 }
  );
  const deadline = Date.now() + 30000;
  while (Date.now() < deadline) {
    if (fs.existsSync(target) && fs.statSync(target).size > 1000) break;
    Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, 250);
  }
  if (!fs.existsSync(target) || fs.statSync(target).size <= 1000) {
    throw new Error(`Browser did not create a valid PDF for ${input}`);
  }
  const pdf = await PDFDocument.load(fs.readFileSync(target), { updateMetadata: false });
  pdf.setTitle(title);
  pdf.setAuthor(author);
  pdf.setSubject("Industry research report");
  pdf.setCreator("Industry Research Portfolio");
  pdf.setProducer("pdf-lib");
  pdf.setCreationDate(new Date("2026-12-01T00:00:00Z"));
  pdf.setModificationDate(new Date("2026-12-01T00:00:00Z"));
  fs.writeFileSync(target, await pdf.save({ useObjectStreams: false }));
  fs.copyFileSync(target, path.join(rootOutputDir, output));
  fs.rmSync(tempHtml, { force: true });
  try {
    fs.rmSync(profileDir, { recursive: true, force: true });
  } catch {
    // Chromium can release profile files slightly after printing; temporary cleanup is best-effort.
  }
  console.log(`Built ${output}`);
}

