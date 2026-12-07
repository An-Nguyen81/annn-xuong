// Gui tin Telegram cho An. Dung: node scripts/tg.mjs "<noi dung>"  hoac  node scripts/tg.mjs --file <duong-dan.md>
import fs from 'node:fs';

const TOKEN = process.env.TELEGRAM_BOT_TOKEN;
const CHAT = process.env.TELEGRAM_CHAT_ID;
if (!TOKEN || !CHAT) { console.log('Thieu TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID - bo qua'); process.exit(0); }

let text = process.argv.slice(2).join(' ');
if (process.argv[2] === '--file') {
  const f = process.argv[3];
  const body = fs.readFileSync(f, 'utf8');
  text = `📄 ${f}\n\n${body}`;
}
const chunks = [];
for (let i = 0; i < text.length && chunks.length < 3; i += 3900) chunks.push(text.slice(i, i + 3900));
for (const c of chunks) {
  const r = await fetch(`https://api.telegram.org/bot${TOKEN}/sendMessage`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ chat_id: CHAT, text: c, disable_web_page_preview: true }),
  });
  if (!r.ok) console.log('Telegram loi', r.status, (await r.text()).slice(0, 200));
}
