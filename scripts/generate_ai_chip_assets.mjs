import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { parse } from "csv-parse/sync";
import writeExcelFile from "write-excel-file/node";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const reportDir = path.join(root, "reports", "china-ai-chips");
const assetDir = path.join(reportDir, "assets");
const outputDir = path.join(reportDir, "output");
const rootOutputDir = path.join(root, "output");
for (const dir of [assetDir, outputDir, rootOutputDir]) fs.mkdirSync(dir, { recursive: true });

const C = {
  ink: "#14213D",
  teal: "#2A9D8F",
  tealDark: "#1F776E",
  gold: "#E9C46A",
  coral: "#E76F51",
  blue: "#457B9D",
  purple: "#7251B5",
  paper: "#F7F8FA",
  white: "#FFFFFF",
  gray: "#5F6B7A",
  line: "#D6DBE1"
};

const esc = (value) =>
  String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");

function wrap(text, width = 20) {
  const words = String(text).split(/\s+/);
  const lines = [];
  let line = "";
  for (const word of words) {
    if ((line + " " + word).trim().length > width && line) {
      lines.push(line);
      line = word;
    } else {
      line = (line + " " + word).trim();
    }
  }
  if (line) lines.push(line);
  return lines;
}

function multi(x, y, text, options = {}) {
  const { width = 20, size = 14, lineHeight = 18, fill = C.ink, weight = 600, anchor = "start" } = options;
  return wrap(text, width)
    .map(
      (line, i) =>
        `<text x="${x}" y="${y + i * lineHeight}" font-size="${size}" font-weight="${weight}" fill="${fill}" text-anchor="${anchor}">${esc(line)}</text>`
    )
    .join("");
}

function valueChain(lang) {
  const zh = lang === "zh";
  const title = zh ? "国产 AI 芯片：产业链、软件栈与关键依赖" : "China's AI Chips: Value Chain, Software Stack and Critical Dependencies";
  const subtitle = zh
    ? "竞争力取决于芯片、制造、内存、互连、软件和集群交付的共同优化"
    : "Competitiveness depends on joint optimization across chips, manufacturing, memory, interconnect, software and cluster delivery";
  const stages = zh
    ? [
        ["01 设计与 IP", ["架构 / EDA", "CPU · GPU · NPU IP", "验证与实现"]],
        ["02 芯片产品", ["训练加速器", "推理加速器", "边缘 / 汽车 SoC"]],
        ["03 制造与封装", ["晶圆制程", "HBM", "先进封装"]],
        ["04 板卡与集群", ["加速卡 / OAM", "AI 服务器", "高速互连"]],
        ["05 软件栈", ["驱动 / 编译器", "算子 / 框架", "模型迁移"]],
        ["06 生产部署", ["集群管理", "稳定运行", "重复采购"]]
      ]
    : [
        ["01 Design & IP", ["Architecture / EDA", "CPU · GPU · NPU IP", "Verification"]],
        ["02 Chip product", ["Training", "Inference", "Edge / auto SoC"]],
        ["03 Fab & package", ["Process", "HBM", "Advanced package"]],
        ["04 Card & cluster", ["Accelerator card", "AI server", "High-speed I/O"]],
        ["05 Software", ["Driver / compiler", "Operator / framework", "Model migration"]],
        ["06 Production", ["Cluster control", "Stable workload", "Repeat purchase"]]
      ];
  const note = zh
    ? "来源：公司年度报告、SEC 披露与华为昇腾官方页面，作者整理。详细口径见 source_log.csv。"
    : "Source: annual reports, SEC filings and Huawei Ascend official pages, author's synthesis. Definitions are in source_log.csv.";
  const colors = [C.blue, C.teal, C.coral, C.purple, "#B88728", C.tealDark];
  let body = "";
  const startX = 45;
  const gap = 190;
  stages.forEach((stage, i) => {
    const x = startX + i * gap;
    body += `<rect x="${x}" y="190" width="170" height="280" rx="16" fill="${[C.blue, C.teal, C.coral, C.purple, "#B88728", C.tealDark][i]}1E" stroke="${C.line}"/>`;
    body += `<circle cx="${x + 30}" cy="224" r="18" fill="${colors[i]}"/>`;
    body += `<text x="${x + 30}" y="230" font-size="15" font-weight="800" fill="white" text-anchor="middle">${i + 1}</text>`;
    body += multi(x + 58, 230, stage[0].replace(/^\d+\s*/, ""), { width: 14, size: 15, weight: 800 });
    stage[1].forEach((item, j) => {
      body += `<rect x="${x + 15}" y="${266 + j * 57}" width="140" height="42" rx="9" fill="${C.white}" stroke="${C.line}"/>`;
      body += multi(x + 85, 291 + j * 57, item, { width: 18, lineHeight: 15, size: 13, anchor: "middle" });
    });
    if (i < stages.length - 1) {
      body += `<path d="M ${x + 174} 330 H ${x + 188}" stroke="${C.gray}" stroke-width="3" marker-end="url(#arrow)"/>`;
    }
  });
  const dependencies = zh
    ? ["先进制程", "HBM 与存储", "高速互连", "EDA 与 IP", "模型与开发者生态"]
    : ["Leading process", "HBM & memory", "High-speed I/O", "EDA & IP", "Models & developers"];
  let dep = "";
  dependencies.forEach((item, i) => {
    const x = 80 + i * 205;
    dep += `<rect x="${x}" y="545" width="180" height="46" rx="23" fill="${C.ink}"/>`;
    dep += `<text x="${x + 90}" y="575" font-size="15" font-weight="700" fill="white" text-anchor="middle">${esc(item)}</text>`;
  });
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="650" viewBox="0 0 1160 650" role="img" aria-label="${esc(title)}">
  <defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="${C.gray}"/></marker></defs>
  <rect width="1160" height="650" fill="${C.paper}"/>
  <text x="45" y="62" font-size="30" font-weight="850" fill="${C.ink}">${esc(title)}</text>
  <text x="45" y="101" font-size="17" fill="${C.gray}">${esc(subtitle)}</text>
  ${body}
  <path d="M 45 505 H 1115" stroke="${C.line}" stroke-width="2"/>
  <text x="45" y="530" font-size="15" font-weight="750" fill="${C.ink}">${zh ? "关键依赖" : "Critical dependencies"}</text>
  ${dep}
  <text x="45" y="625" font-size="13" fill="${C.gray}">${esc(note)}</text>
</svg>`;
}

function segmentScorecard(lang) {
  const zh = lang === "zh";
  const title = zh ? "AI 芯片细分位置：系统要求与证据强度" : "AI-Chip Segments: System Requirements and Evidence Strength";
  const subtitle = zh
    ? "评级为作者基于年度报告和官方资料的定性判断；不代表市场份额或投资评级"
    : "Ratings are the author's qualitative assessment from annual reports and official sources; not market share or investment ratings";
  const headers = zh
    ? ["细分位置", "算力强度", "软件生态", "制造依赖", "商业验证", "本地供给广度"]
    : ["Segment", "Compute intensity", "Software ecosystem", "Manufacturing dependency", "Commercial evidence", "China supply breadth"];
  const rows = zh
    ? [
        ["云端训练/推理加速器", "很高", "很高", "很高", "高", "中等"],
        ["定制 ASIC 与互连", "高", "高", "高", "中高", "中等"],
        ["边缘 AI SoC", "中高", "中高", "中等", "高", "较广"],
        ["汽车 AI SoC", "高", "很高", "高", "中高", "中高"],
        ["NPU IP / 设计服务", "高", "高", "中等", "中高", "较窄"],
        ["FPGA / 异构计算", "中高", "中高", "高", "中高", "中等"]
      ]
    : [
        ["Cloud training/inference", "Very high", "Very high", "Very high", "High", "Medium"],
        ["Custom ASIC / I/O", "High", "High", "High", "Med-High", "Medium"],
        ["Edge AI SoC", "Med-High", "Med-High", "Medium", "High", "Broad"],
        ["Automotive AI SoC", "High", "Very high", "High", "Med-High", "Med-High"],
        ["NPU IP / design", "High", "High", "Medium", "Med-High", "Narrow"],
        ["FPGA / heterogeneous", "Med-High", "Med-High", "High", "Med-High", "Medium"]
      ];
  const score = (v) => {
    if (["很高", "Very high"].includes(v)) return [C.tealDark, C.white];
    if (["高", "High"].includes(v)) return ["#4C9F91", C.white];
    if (["中高", "Med-High"].includes(v)) return ["#83BFB5", C.ink];
    if (["中等", "Medium"].includes(v)) return ["#B8DCD5", C.ink];
    if (["较广", "Broad"].includes(v)) return ["#9DBFD1", C.ink];
    if (["较窄", "Narrow"].includes(v)) return ["#D5E3EC", C.ink];
    return [C.pale || "#E9EDF1", C.ink];
  };
  const xs = [45, 350, 500, 650, 800, 950];
  const ws = [305, 150, 150, 150, 150, 160];
  let table = "";
  headers.forEach((h, i) => {
    table += `<rect x="${xs[i]}" y="155" width="${ws[i]}" height="58" rx="8" fill="${C.ink}"/>`;
    table += multi(xs[i] + ws[i] / 2, 178, h, { width: 17, size: 13, lineHeight: 15, fill: C.white, weight: 750, anchor: "middle" });
  });
  rows.forEach((row, r) => {
    const y = 222 + r * 62;
    row.forEach((cell, c) => {
      const [bg, fg] = c === 0 ? [C.white, C.ink] : score(cell);
      table += `<rect x="${xs[c]}" y="${y}" width="${ws[c]}" height="54" rx="7" fill="${bg}" stroke="${C.line}"/>`;
      table += `<text x="${xs[c] + (c === 0 ? 16 : ws[c] / 2)}" y="${y + 33}" font-size="14" font-weight="${c === 0 ? 750 : 700}" fill="${fg}" text-anchor="${c === 0 ? "start" : "middle"}">${esc(cell)}</text>`;
    });
  });
  const note = zh
    ? "注：制造依赖越高，越受先进制程、HBM、封装与供应变化影响；商业验证来自已披露收入和量产产品。"
    : "Note: higher manufacturing dependency means greater sensitivity to leading-edge process, HBM, packaging and supply changes; commercial evidence reflects disclosed revenue and volume products.";
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="650" viewBox="0 0 1160 650" role="img" aria-label="${esc(title)}">
  <rect width="1160" height="650" fill="${C.paper}"/>
  <text x="45" y="62" font-size="30" font-weight="850" fill="${C.ink}">${esc(title)}</text>
  <text x="45" y="101" font-size="17" fill="${C.gray}">${esc(subtitle)}</text>
  ${table}
  <text x="45" y="625" font-size="13" fill="${C.gray}">${esc(note)}</text>
</svg>`;
}

function readCsv(relativePath) {
  return parse(fs.readFileSync(path.join(reportDir, relativePath), "utf8"), {
    columns: true,
    skip_empty_lines: true,
    bom: true,
    relax_column_count: true
  });
}

const financialRows = readCsv("data/company_financials.csv");
const chartRows = financialRows.map((row) => ({
  company: row.company,
  group: row.country_or_region === "China" ? "China" : "Overseas",
  growth: Number(row.revenue_growth_pct),
  gross: Number(row.gross_margin_pct),
  rd: Number(row.rd_intensity_pct)
}));

function growthMarginMap(lang) {
  const zh = lang === "zh";
  const title = zh ? "收入增长与毛利率：公开上市公司" : "Revenue Growth and Gross Margin: Listed Comparables";
  const subtitle = zh
    ? "横轴为对数刻度；气泡大小表示研发强度。高增长、高毛利与高研发投入并不等同。"
    : "The horizontal axis is logarithmic; bubble size represents R&D intensity. High growth, high gross margin and high R&D are distinct dimensions.";
  const W = 1160;
  const H = 720;
  const left = 95;
  const right = 1090;
  const top = 155;
  const bottom = 585;
  const xMin = Math.log10(10);
  const xMax = Math.log10(500);
  const yMin = 20;
  const yMax = 100;
  const xScale = (v) => left + ((Math.log10(v) - xMin) / (xMax - xMin)) * (right - left);
  const yScale = (v) => bottom - ((v - yMin) / (yMax - yMin)) * (bottom - top);
  const offsets = {
    Cambricon: [-8, -17], Hygon: [8, 17], Biren: [8, -15], "Jingjia Micro": [-10, 18],
    Intellifusion: [9, 17], Rockchip: [8, -15], Allwinner: [8, 18], VeriSilicon: [8, -16],
    "Fudan Microelectronics": [8, 18], "Horizon Robotics": [8, -16], "Black Sesame": [8, 17],
    NVIDIA: [8, -16], AMD: [8, 18], Broadcom: [8, -16], Marvell: [8, 18], Arm: [8, 18], Synopsys: [8, -16]
  };
  const labels = zh
    ? { Cambricon: "寒武纪", Hygon: "海光信息", Biren: "壁仞科技", "Jingjia Micro": "景嘉微", Intellifusion: "云天励飞", Rockchip: "瑞芯微", Allwinner: "全志科技", VeriSilicon: "芯原股份", "Fudan Microelectronics": "复旦微电", "Horizon Robotics": "地平线", "Black Sesame": "黑芝麻智能" }
    : {};
  const ticks = [10, 20, 50, 100, 200, 500];
  const grid = ticks.map((tick) => {
    const x = xScale(tick);
    return `<line x1="${x}" y1="${top}" x2="${x}" y2="${bottom}" stroke="${C.line}"/><text x="${x}" y="${bottom + 25}" font-size="12" fill="${C.gray}" text-anchor="middle">${tick}%</text>`;
  }).join("") +
    [20, 40, 60, 80, 100].map((tick) => {
      const y = yScale(tick);
      return `<line x1="${left}" y1="${y}" x2="${right}" y2="${y}" stroke="${C.line}"/><text x="${left - 12}" y="${y + 4}" font-size="12" fill="${C.gray}" text-anchor="end">${tick}%</text>`;
    }).join("");
  let points = "";
  chartRows.forEach((row) => {
    const x = xScale(row.growth);
    const y = yScale(row.gross);
    const r = Math.max(6, Math.min(15, 6 + row.rd / 18));
    const fill = row.group === "China" ? C.teal : C.coral;
    const label = zh ? labels[row.company] || row.company : row.company;
    const [dx, dy] = offsets[row.company] || [7, -8];
    points += `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" fill-opacity="0.78" stroke="white" stroke-width="2"/>`;
    points += `<text x="${x + dx}" y="${y + dy}" font-size="11.5" font-weight="700" fill="${C.ink}" text-anchor="${dx < 0 ? "end" : "start"}">${esc(label)}</text>`;
  });
  const source = zh
    ? "来源：各公司最新年度报告或监管披露，作者计算。华为昇腾未单独披露财务数据。"
    : "Source: latest annual reports or regulatory filings; author's calculations. Huawei Ascend does not disclose separate financials.";
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(title)}">
  <rect width="${W}" height="${H}" fill="${C.paper}"/>
  <text x="55" y="60" font-size="30" font-weight="850" fill="${C.ink}">${esc(title)}</text>
  <text x="55" y="99" font-size="16" fill="${C.gray}">${esc(subtitle)}</text>
  <circle cx="790" cy="130" r="7" fill="${C.teal}"/><text x="806" y="135" font-size="13" fill="${C.ink}">${zh ? "中国企业" : "Chinese company"}</text>
  <circle cx="920" cy="130" r="7" fill="${C.coral}"/><text x="936" y="135" font-size="13" fill="${C.ink}">${zh ? "海外基准" : "Overseas benchmark"}</text>
  <circle cx="1040" cy="130" r="10" fill="#9AA3AD"/><text x="1057" y="135" font-size="13" fill="${C.ink}">${zh ? "研发强度" : "R&amp;D intensity"}</text>
  ${grid}
  <line x1="${left}" y1="${bottom}" x2="${right}" y2="${bottom}" stroke="${C.gray}" stroke-width="2"/>
  <line x1="${left}" y1="${top}" x2="${left}" y2="${bottom}" stroke="${C.gray}" stroke-width="2"/>
  <text x="${(left + right) / 2}" y="${bottom + 55}" font-size="14" font-weight="700" fill="${C.ink}" text-anchor="middle">${zh ? "收入增速" : "Revenue growth"}</text>
  <text x="25" y="${(top + bottom) / 2}" font-size="14" font-weight="700" fill="${C.ink}" text-anchor="middle" transform="rotate(-90 25 ${(top + bottom) / 2})">${zh ? "毛利率" : "Gross margin"}</text>
  ${points}
  <text x="55" y="${H - 30}" font-size="13" fill="${C.gray}">${esc(source)}</text>
</svg>`;
}

fs.writeFileSync(path.join(assetDir, "value-chain.zh-CN.svg"), valueChain("zh"));
fs.writeFileSync(path.join(assetDir, "value-chain.en.svg"), valueChain("en"));
fs.writeFileSync(path.join(assetDir, "segment-scorecard.zh-CN.svg"), segmentScorecard("zh"));
fs.writeFileSync(path.join(assetDir, "segment-scorecard.en.svg"), segmentScorecard("en"));
fs.writeFileSync(path.join(assetDir, "growth-margin-map.zh-CN.svg"), growthMarginMap("zh"));
fs.writeFileSync(path.join(assetDir, "growth-margin-map.en.svg"), growthMarginMap("en"));

function sheetSpec(name, rows) {
  const headers = Object.keys(rows[0] || {});
  return {
    sheet: name,
    data: [],
    objects: rows,
    columns: headers.map((header) => ({
      name: header,
      key: header,
      value: (row) => row[header],
      width: Math.min(
        Math.max(header.length + 2, ...rows.slice(0, 100).map((row) => String(row[header] ?? "").length + 2), 12),
        48
      )
    })),
    stickyRowsCount: 1,
    stickyColumnsCount: 0
  };
}

const metadata = [
  { field: "Report", value: "China's AI Chips and Accelerators" },
  { field: "Data cutoff", value: "2026-12-01" },
  { field: "Financial period", value: "Latest annual fiscal year filed before the cutoff" },
  { field: "Units", value: "Revenue and cash-flow values are local-currency billions; margins and growth are percentages." },
  { field: "Calculation", value: "Gross margin = 1 - cost of revenue / revenue; R&D intensity = R&D / revenue; operating-cash-flow margin = operating cash flow / revenue." },
  { field: "Scope", value: "12 Chinese companies plus six overseas benchmarks; Huawei Ascend is not separately audited." },
  { field: "Disclaimer", value: "Public research only; not investment advice." }
];

const workbookPath = path.join(outputDir, "china_ai_chips_company_comparison.xlsx");
await writeExcelFile([
  sheetSpec("Core Financials", financialRows),
  sheetSpec("Company Comparison", readCsv("company_comparison.csv")),
  sheetSpec("Segment Scorecard", readCsv("data/segment_scorecard.csv")),
  sheetSpec("Source Log", readCsv("source_log.csv")),
  sheetSpec("Read Me", metadata)
]).toFile(workbookPath);
fs.copyFileSync(workbookPath, path.join(rootOutputDir, "china_ai_chips_company_comparison.xlsx"));

console.log("Generated AI-chip SVGs and Excel workbook");

