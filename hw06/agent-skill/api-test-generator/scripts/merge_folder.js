#!/usr/bin/env node
// Replace the items of ONE root-level folder in a Postman v2.1 collection.
// Usage:
//   node merge_folder.js --collection <path> --folder "<FR folder>" --items <items.json>
// Keeps info, collection-level event (X-Student-Id pre-request), variable,
// "00 Setup" and every other folder unchanged. Built-in modules only.
'use strict';

const fs = require('fs');
const path = require('path');

function fail(msg) {
  console.error(`ERROR: ${msg}`);
  process.exit(1);
}

function parseArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i++) {
    const key = argv[i];
    if (!key.startsWith('--')) fail(`unexpected argument "${key}"`);
    const value = argv[i + 1];
    if (value === undefined || value.startsWith('--')) fail(`missing value for ${key}`);
    args[key.slice(2)] = value;
    i++;
  }
  for (const k of ['collection', 'folder', 'items']) {
    if (!args[k]) fail(`missing --${k}`);
  }
  return args;
}

function readJson(file, label) {
  let text;
  try {
    text = fs.readFileSync(file, 'utf8');
  } catch (e) {
    fail(`cannot read ${label} "${file}": ${e.message}`);
  }
  if (text.charCodeAt(0) === 0xfeff) text = text.slice(1);
  try {
    return JSON.parse(text);
  } catch (e) {
    fail(`${label} "${file}" is not valid JSON: ${e.message}`);
  }
}

// Collect request names recursively (items may contain sub-folders).
function collectRequests(items, out) {
  for (const it of items) {
    if (Array.isArray(it.item)) collectRequests(it.item, out);
    else out.push(it);
  }
  return out;
}

const args = parseArgs(process.argv.slice(2));
const collectionPath = path.resolve(args.collection);
const itemsPath = path.resolve(args.items);

const collection = readJson(collectionPath, 'collection');
const items = readJson(itemsPath, 'items');

if (!Array.isArray(collection.item)) fail('collection has no root "item" array');
if (!Array.isArray(items)) fail('items.json must be a JSON array of Postman v2.1 items');

const folder = collection.item.find((it) => it.name === args.folder && Array.isArray(it.item));
if (!folder) {
  const names = collection.item.map((it) => `"${it.name}"`).join(', ');
  fail(`folder "${args.folder}" not found at root level (available: ${names}). No folder was created.`);
}

// Validate request names.
const requests = collectRequests(items, []);
if (requests.length === 0) fail('items.json contains no request');
const seen = new Set();
const errors = [];
for (const r of requests) {
  const name = r.name;
  if (typeof name !== 'string' || !(name.startsWith('TC-FR') || name.startsWith('PRE TC-FR'))) {
    errors.push(`invalid name "${name}" (must start with "TC-FR" or "PRE TC-FR")`);
  }
  if (!r.request) errors.push(`item "${name}" has no "request"`);
  if (seen.has(name)) errors.push(`duplicate name "${name}"`);
  seen.add(name);
}
if (errors.length) fail(`items.json rejected:\n  - ${errors.join('\n  - ')}`);

const before = collectRequests(folder.item, []).length;
folder.item = items;

const out = JSON.stringify(collection, null, 2) + '\n';
fs.writeFileSync(collectionPath, out, 'utf8');

// Re-read and re-parse to confirm the written file is valid JSON.
const check = readJson(collectionPath, 'written collection');
const checkFolder = check.item.find((it) => it.name === args.folder);
const after = collectRequests(checkFolder.item, []).length;
const pre = requests.filter((r) => r.name.startsWith('PRE ')).length;

console.log(`Collection : ${collectionPath}`);
console.log(`Folder     : ${args.folder}`);
console.log(`Requests   : before ${before} -> after ${after} (PRE: ${pre}, TC: ${after - pre})`);
console.log('JSON valid : yes (re-parsed after write)');
