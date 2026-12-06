#!/usr/bin/env node
// Builds 1 lesson page: puts lesson.json into assets/lesson-template.html.
// Usage: node build-lesson.mjs <lesson.json> <out.html>
import fs from 'node:fs';

const BLOCKS = {
  p: ['text'], list: ['items'], code: ['code'], note: ['text'], table: ['head', 'rows'],
  quick: ['q', 'options'], quiz: ['q', 'options'], reveal: ['label', 'text'], versions: ['items'],
  flow: ['steps'], timeline: ['items'], parsons: ['task', 'lines'], sources: ['items'],
  links: ['items'], glossary: ['items'],
};

const [input, output] = process.argv.slice(2);
if (!input || !output) {
  console.error('Usage: node build-lesson.mjs <lesson.json> <out.html>');
  process.exit(2);
}
const lesson = JSON.parse(fs.readFileSync(input, 'utf8'));
const errors = [];
for (const key of ['title', 'project', 'date', 'level', 'short', 'sections']) {
  if (lesson[key] == null) errors.push(`missing top-level "${key}"`);
}
for (const [si, s] of (lesson.sections ?? []).entries()) {
  if (!s.id || !s.title || !Array.isArray(s.blocks)) errors.push(`section ${si}: needs id, title, blocks`);
  for (const [bi, b] of (s.blocks ?? []).entries()) {
    const need = BLOCKS[b.type];
    if (!need) { errors.push(`${s.id} block ${bi}: unknown type "${b.type}"`); continue; }
    for (const k of need) if (b[k] == null) errors.push(`${s.id} block ${bi} (${b.type}): missing "${k}"`);
    if ((b.type === 'quick' || b.type === 'quiz') && b.options.filter((o) => o.correct).length !== 1) {
      errors.push(`${s.id} block ${bi} (${b.type}): needs exactly 1 correct option`);
    }
  }
}
if (errors.length) {
  console.error(errors.join('\n'));
  process.exit(1);
}
const template = fs.readFileSync(new URL('../assets/lesson-template.html', import.meta.url), 'utf8');
const data = JSON.stringify(lesson).replace(/</g, '\\u003c');
const page = template
  .replace('/*LESSON*/null', () => data)
  .replace('<title>Lesson</title>', () => `<title>${lesson.title.replace(/[&<>]/g, '')}</title>`);
fs.writeFileSync(output, page);
console.log(`wrote ${output} (${page.length} bytes)`);
