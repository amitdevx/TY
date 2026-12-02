/* Execute the Chapter 5 Express example and expose its documented limits.
 * Install dependencies outside the vault:
 *   npm install --prefix /tmp/sem6-auth-phase2 express@5 bcrypt@6 jsonwebtoken@9
 * Run from the repository root:
 *   node 11-Tracking/verification/web_auth.cjs
 * Uses a random test key and ephemeral loopback port; no account data persists.
 */
const assert = require('node:assert/strict');
const { randomBytes } = require('node:crypto');
const { createRequire } = require('node:module');
const fs = require('node:fs');
const path = require('node:path');

const root = path.resolve(__dirname, '../..');
const note = fs.readFileSync(path.join(root, '02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5.md'), 'utf8');
const section = note.split('### Complete Express example (executed in an isolated check)')[1]
  .split('### Limits of the teaching example')[0];
const source = section.match(/```javascript\n([\s\S]*?)\n```/)[1]
  .replace(/app\.listen\(3000, \(\) => console\.log\([^\n]+\);/, 'module.exports = app;');
const requireDemo = createRequire('/tmp/sem6-auth-phase2/package.json');
process.env.JWT_SECRET_B64 = randomBytes(48).toString('base64');
const demoModule = { exports: {} };
new Function('require', 'module', 'process', source)(requireDemo, demoModule, process);
const server = demoModule.exports.listen(0, '127.0.0.1');

async function run() {
  await new Promise(resolve => server.once('listening', resolve));
  const base = `http://127.0.0.1:${server.address().port}`;
  let checks = 0;
  async function request(route, method = 'GET', body, token) {
    const response = await fetch(base + route, {
      method,
      headers: {
        ...(body === undefined ? {} : { 'Content-Type': 'application/json' }),
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
      },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
    return { status: response.status, body: await response.json() };
  }
  function status(result, expected) {
    assert.equal(result.status, expected, JSON.stringify(result));
    checks++;
  }
  status(await request('/register', 'POST', { email: 'bad', password: 'goodPassword1' }), 400);
  status(await request('/register', 'POST', { email: 'a@example.test', password: 'short' }), 400);
  status(await request('/register', 'POST', { email: 'a@example.test', password: '😀'.repeat(20) }), 400);
  const registered = await request('/register', 'POST', { email: 'A@EXAMPLE.TEST', password: 'goodPassword1', role: 'admin' });
  status(registered, 201);
  assert.equal(registered.body.role, 'student'); checks++;
  status(await request('/register', 'POST', { email: 'a@example.test', password: 'otherPassword1' }), 409);
  status(await request('/login', 'POST', { email: 'a@example.test', password: 'wrongPassword1' }), 401);
  const login = await request('/login', 'POST', { email: 'a@example.test', password: 'goodPassword1' });
  status(login, 200);
  assert.equal(typeof login.body.accessToken, 'string'); checks++;
  status(await request('/me'), 401);
  const mine = await request('/me', 'GET', undefined, login.body.accessToken);
  status(mine, 200);
  assert.equal(mine.body.role, 'student'); checks++;
  status(await request('/admin/reports', 'GET', undefined, login.body.accessToken), 403);
  status(await request('/me', 'GET', undefined, login.body.accessToken + 'x'), 401);
  const jwt = requireDemo('jsonwebtoken');
  const expired = jwt.sign({ role: 'student' }, Buffer.from(process.env.JWT_SECRET_B64, 'base64'), {
    algorithm: 'HS256', subject: registered.body.id, issuer: 'semester-vi-demo',
    audience: 'semester-vi-api', expiresIn: -1,
  });
  status(await request('/me', 'GET', undefined, expired), 401);
  const race = await Promise.all([
    request('/register', 'POST', { email: 'race@example.test', password: 'firstPassword1' }),
    request('/register', 'POST', { email: 'race@example.test', password: 'secondPassword2' }),
  ]);
  assert.deepEqual(race.map(result => result.status), [201, 201]); checks++;
  console.log(`Node ${process.version}, Express ${requireDemo('express/package.json').version}, bcrypt ${requireDemo('bcrypt/package.json').version}, jsonwebtoken ${requireDemo('jsonwebtoken/package.json').version}`);
  console.log(`${checks} assertions passed; simultaneous registration reproduced duplicate 201 responses for one email`);
}

run().then(() => server.close(), error => {
  server.close();
  console.error(error);
  process.exitCode = 1;
});
