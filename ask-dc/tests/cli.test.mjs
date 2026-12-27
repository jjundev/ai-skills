import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const CLI = fileURLToPath(new URL('../scripts/dc.mjs', import.meta.url));
const run = (...args) => spawnSync(process.execPath, [CLI, ...args], { encoding: 'utf8' });

for (const [label, args] of [
    ['no command', []],
    ['unknown command', ['write', 'x']],
    ['unknown option', ['list', 'shaving', '--bogus']],
    ['missing gallery', ['list']],
    ['limit out of range', ['list', 'shaving', '--limit', '99']],
    ['conflicting type hints', ['list', 'shaving', '--mgallery', '--mini']],
    ['bad post url', ['read', 'https://example.com/']],
    ['bad second post url', ['read', 'https://gall.dcinside.com/board/view/?id=shaving&no=1', 'https://example.com/']],
    ['missing post url', ['read']],
]) {
    test(`argument error exits 2: ${label}`, () => {
        const result = run(...args);
        assert.equal(result.status, 2, result.stderr);
        assert.equal(result.stdout, '');
        assert.equal(JSON.parse(result.stderr).error.code, 'ARG');
    });
}

// ---------- read output with a stubbed fetch ----------

const fixture = (name) => readFileSync(new URL(`./fixtures/${name}`, import.meta.url), 'utf8');
const STUB = new URL('./fixtures/stub-fetch.mjs', import.meta.url).href;
const postUrl = (no) => `https://gall.dcinside.com/board/view/?id=shaving&no=${no}`;
const VIEW = { method: 'GET', match: '/board/view/', body: fixture('view-general.html') };

function runStubbed(routes, ...args) {
    const result = spawnSync(process.execPath, ['--import', STUB, CLI, ...args], {
        encoding: 'utf8',
        env: { ...process.env, DC_STUB_ROUTES: JSON.stringify(routes) },
    });
    return { ...result, fetched: result.stderr.split('\n').filter((line) => line.startsWith('FETCH ')) };
}

test('single read: success is still a bare array with exit 0', () => {
    const result = runStubbed([{ method: 'POST', match: '', body: fixture('comments.json') }, VIEW], 'read', postUrl(1), '--comment-limit', '3');
    assert.equal(result.status, 0, result.stderr);
    assert.deepEqual(JSON.parse(result.stdout).map((row) => row.type), ['POST', 'COMMENT', 'COMMENT', 'REPLY']);
});

test('single read: blocked comments print the body as a partial post and exit 5', () => {
    const result = runStubbed([{ method: 'POST', match: '', status: 403, body: '{"comments":[]}' }, VIEW], 'read', postUrl(1));
    assert.equal(result.status, 5, result.stderr);
    const output = JSON.parse(result.stdout);
    assert.equal(output.blocked, true);
    assert.equal(output.error.code, 'BLOCKED');
    assert.equal(output.results.length, 1);
    assert.equal(output.results[0].url, postUrl(1));
    assert.equal(output.results[0].partial, true);
    assert.match(output.results[0].rows[0].content, /본론만 간다/);
});

test('single read: a blocked post page still prints only an error and exits 5', () => {
    const result = runStubbed([{ method: 'GET', match: '', status: 403, body: 'denied' }], 'read', postUrl(1));
    assert.equal(result.status, 5);
    assert.equal(result.stdout, '');
    assert.match(result.stderr, /"code":"BLOCKED"/);
});

test('several addresses: blocked comments keep every body so far and skip later addresses', () => {
    const result = runStubbed([
        { method: 'POST', match: 'no=1&', body: fixture('comments.json') },
        { method: 'POST', match: 'no=2&', status: 429, body: '{"comments":[]}' },
        VIEW,
    ], 'read', postUrl(1), postUrl(2), postUrl(3));
    assert.equal(result.status, 5, result.stderr);
    const { results } = JSON.parse(result.stdout);
    assert.deepEqual(results.map((r) => [r.url, r.partial === true]), [[postUrl(1), false], [postUrl(2), true]]);
    assert.equal(results[1].rows[0].type, 'POST');
    assert.equal(result.fetched.some((line) => line.includes('no=3')), false);
});
