// Preloaded into dc.mjs by cli.test.mjs (`node --import`): offline fetch, no delays.
// DC_STUB_ROUTES is JSON [{ method, match, status, headers, body }]; first match wins.
// Every request is logged to stderr as "FETCH <method> <url>".
import { timing } from '../../adapter/http.js';

timing.gapMs = 0;
timing.retryDelayMs = 0;
const routes = JSON.parse(process.env.DC_STUB_ROUTES);

globalThis.fetch = async (url, { method = 'GET', body: sent } = {}) => {
    process.stderr.write(`FETCH ${method} ${url}\n`);
    const route = routes.find((r) => r.method === method && `${url} ${sent ?? ''}`.includes(r.match));
    if (!route) throw new Error(`unrouted fetch: ${url}`);
    return new Response(route.body, { status: route.status ?? 200, headers: route.headers });
};
