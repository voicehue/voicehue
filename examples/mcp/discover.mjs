#!/usr/bin/env node
// VoiceHue's stateless JSON endpoint, Node 20+.
const protocolVersion = '2025-06-18';
const headers = {
  'Content-Type': 'application/json',
  Accept: 'application/json, text/event-stream',
};
let stage = 'initialize';

class DiscoveryError extends Error {}

async function post(method, params, id) {
  stage = method;
  const response = await fetch('https://voicehue.com/mcp', {
    method: 'POST',
    redirect: 'error',
    signal: AbortSignal.timeout(12_000),
    headers,
    body: JSON.stringify({ jsonrpc: '2.0', method, params, id }),
  });
  if (!response.ok) throw new DiscoveryError(`HTTP ${response.status}`);
  if (id === undefined) {
    if (response.status !== 202) throw new DiscoveryError('Expected HTTP 202');
    return;
  }
  const reply = await response.json();
  if (reply?.jsonrpc !== '2.0' || reply.id !== id || 'error' in reply || !reply.result) {
    throw new DiscoveryError('Invalid JSON-RPC response or server error');
  }
  return reply.result;
}

try {
  const server = await post('initialize', {
    protocolVersion,
    capabilities: {},
    clientInfo: { name: 'voicehue-examples', version: '1.0.0' },
  }, 1);
  if (server.protocolVersion !== protocolVersion || server.serverInfo?.name !== 'voicehue') {
    throw new DiscoveryError('Unexpected server or protocol version');
  }
  headers['MCP-Protocol-Version'] = server.protocolVersion;
  await post('notifications/initialized', {});
  const result = await post('tools/list', {}, 2);
  if (!Array.isArray(result.tools)) throw new DiscoveryError('Expected a tools array');
  if ('nextCursor' in result) throw new DiscoveryError('Unexpected pagination');
  const names = result.tools.map(tool => tool?.name);
  if (names.some(name => typeof name !== 'string' || !name.trim() || /[\r\n]/.test(name))) {
    throw new DiscoveryError('Invalid tool name');
  }
  console.log([`${server.serverInfo.name} ${server.protocolVersion}`, ...names.sort()].join('\n'));
} catch (error) {
  const reason = error instanceof DiscoveryError ? error.message : 'Request failed or invalid JSON';
  console.error(`${stage}: ${reason}`);
  process.exitCode = 1;
}
