#!/usr/bin/env node
// Summarize a Newman JSON report (results.json) as Markdown tables for 08_run.md.
// Usage:
//   node summarize_run.js --results <results.json> --prefix TC-FR01
// Groups run.executions by request name. TC rows = requests whose name starts with
// --prefix. Requests of "00 Setup" and "PRE ..." are not counted as TC, but any
// failure in them is reported. Built-in modules only.
'use strict';

const fs = require('fs');

function fail(msg) {
  console.error(`ERROR: ${msg}`);
  process.exit(1);
}

const argv = process.argv.slice(2);
const args = {};
for (let i = 0; i < argv.length; i += 2) {
  if (!argv[i].startsWith('--') || argv[i + 1] === undefined) fail(`bad arguments near "${argv[i]}"`);
  args[argv[i].slice(2)] = argv[i + 1];
}
if (!args.results) fail('missing --results');
if (!args.prefix) fail('missing --prefix');

let text;
try {
  text = fs.readFileSync(args.results, 'utf8');
} catch (e) {
  fail(`cannot read "${args.results}": ${e.message}`);
}
if (text.charCodeAt(0) === 0xfeff) text = text.slice(1);
let data;
try {
  data = JSON.parse(text);
} catch (e) {
  fail(`"${args.results}" is not valid JSON: ${e.message}`);
}
const executions = data && data.run && data.run.executions;
if (!Array.isArray(executions)) fail('results.json has no run.executions array');

// Map request id -> parent folder name, to recognise "00 Setup" requests.
const parentOf = {};
(function walk(items, folderName) {
  for (const it of items || []) {
    if (Array.isArray(it.item)) walk(it.item, it.name);
    else parentOf[it.id] = folderName;
  }
})(data.collection && data.collection.item, null);

const esc = (s) => String(s).replace(/\|/g, '\\|').replace(/\r?\n/g, ' ');

// Group by request name (a request may execute several times with data files).
const groups = new Map();
for (const ex of executions) {
  const name = (ex.item && ex.item.name) || '(unnamed)';
  if (!groups.has(name)) {
    groups.set(name, { name, folder: parentOf[ex.item && ex.item.id] || null, runs: 0, statuses: [], pass: 0, fail: 0, failures: [], requestError: null });
  }
  const g = groups.get(name);
  g.runs++;
  if (ex.response && ex.response.code !== undefined) g.statuses.push(ex.response.code);
  if (ex.requestError) {
    const re = ex.requestError;
    g.requestError = re.message || [re.code, re.address && `${re.address}:${re.port}`].filter(Boolean).join(' ') || JSON.stringify(re);
  }
  for (const a of ex.assertions || []) {
    if (a.error) {
      g.fail++;
      g.failures.push(`${a.assertion}: ${a.error.message}`);
    } else {
      g.pass++;
    }
  }
}

const tc = [];
const support = [];
for (const g of groups.values()) {
  const isSetup = g.folder === '00 Setup';
  const isPre = g.name.startsWith('PRE ');
  if (!isSetup && !isPre && g.name.startsWith(args.prefix)) tc.push(g);
  else support.push({ ...g, kind: isSetup ? 'Setup' : isPre ? 'PRE' : 'Khác' });
}

const statusText = (g) => (g.requestError ? `lỗi request: ${g.requestError}` : [...new Set(g.statuses)].join(', ') || '—');
const idOf = (name) => name.split(' ')[0];
const verdict = (g) => (g.fail === 0 && !g.requestError ? 'Pass' : 'Fail');

const lines = [];
lines.push(`Nguồn: \`${args.results}\` — prefix \`${args.prefix}\``);
lines.push('');
lines.push('### Kết quả theo test');
lines.push('');
lines.push('| ID test | Request | Pass/Fail | Status thực tế | Assertion pass | Assertion fail | Assertion fail (thông báo) |');
lines.push('| --- | --- | --- | --- | --- | --- | --- |');
for (const g of tc) {
  lines.push(`| ${esc(idOf(g.name))} | ${esc(g.name)} | ${verdict(g)} | ${esc(statusText(g))} | ${g.pass} | ${g.fail} | ${g.failures.length ? esc(g.failures.join('; ')) : ''} |`);
}
if (tc.length === 0) lines.push(`| — | Không có request nào bắt đầu bằng \`${esc(args.prefix)}\` | | | | | |`);

const supportFails = support.filter((g) => g.fail > 0 || g.requestError);
lines.push('');
lines.push('### Request hỗ trợ (00 Setup, PRE) — không tính là TC');
lines.push('');
lines.push('| Loại | Request | Status | Assertion pass | Assertion fail | Thông báo lỗi |');
lines.push('| --- | --- | --- | --- | --- | --- |');
for (const g of support) {
  lines.push(`| ${g.kind} | ${esc(g.name)} | ${esc(statusText(g))} | ${g.pass} | ${g.fail} | ${g.failures.length ? esc(g.failures.join('; ')) : esc(g.requestError || '')} |`);
}
if (supportFails.length) {
  lines.push('');
  lines.push(`**Cảnh báo:** ${supportFails.length} request hỗ trợ bị fail (${supportFails.map((g) => esc(g.name)).join(', ')}); kết quả TC phụ thuộc có thể không tin cậy.`);
}

const tcPass = tc.filter((g) => verdict(g) === 'Pass').length;
const totalPass = [...groups.values()].reduce((n, g) => n + g.pass, 0);
const totalFail = [...groups.values()].reduce((n, g) => n + g.fail, 0);
lines.push('');
lines.push('### Tổng kết');
lines.push('');
lines.push('| Request đã chạy | Assertion | Pass | Fail | TC pass | TC fail |');
lines.push('| --- | --- | --- | --- | --- | --- |');
lines.push(`| ${executions.length} | ${totalPass + totalFail} | ${totalPass} | ${totalFail} | ${tcPass} | ${tc.length - tcPass} |`);

console.log(lines.join('\n'));
