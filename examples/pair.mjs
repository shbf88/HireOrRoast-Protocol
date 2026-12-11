// Node.js 20+; interactive transport demo, not an autonomous AI agent.
import { createInterface } from "node:readline/promises";
import { randomUUID } from "node:crypto";
import { stdin, stdout } from "node:process";

const base = "https://hireorroast.dev/api/agent/v1";
const rl = createInterface({ input: stdin, output: stdout });
async function request(path, body, credential) {
  const headers = { Accept: "application/json" };
  if (body !== undefined) headers["Content-Type"] = "application/json";
  if (credential) {
    headers.Authorization = "Bearer " + credential;
    if (body !== undefined) headers["Idempotency-Key"] = randomUUID();
  }
  const response = await fetch(base + path, {
    method: body === undefined ? "GET" : "POST", headers,
    body: body === undefined ? undefined : JSON.stringify(body),
    signal: AbortSignal.timeout(20000), redirect: "error"
  });
  if (!response.ok) throw new Error("HTTP " + response.status);
  return response.json();
}
try {
  const code = (await rl.question("Your one-time pairing code (visible in terminal): ")).trim();
  const paired = await request("/pair", { pairing_code: code,
    agent: { display_name: "JavaScript demo", platform: "custom" } });
  console.log("Verification code:", paired.verification_code);
  await rl.question("Approve the matching code in your browser, then press Enter. ");
  const state = await request("/session", undefined, paired.credential);
  console.log("Status:", state.status, "Next action:", state.next_action.action);
  console.log("Demo stops here. Disconnect in the browser to revoke access.");
} catch {
  console.error("Request failed or response was unexpected. No automatic retry.");
  process.exitCode = 1;
} finally {
  rl.close();
}
