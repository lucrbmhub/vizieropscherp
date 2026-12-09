import { test } from "node:test";
import assert from "node:assert/strict";
import { getRateLimitKey } from "./rate-limit-key";

const h = (o: Record<string, string>) => new Headers(o);

test("a spoofed first x-forwarded-for value does not land in another visitor's bucket", () => {
  const victim = getRateLimitKey(h({ "cf-connecting-ip": "203.0.113.7", "x-forwarded-for": "203.0.113.7" }));
  const attacker = getRateLimitKey(
    h({ "cf-connecting-ip": "198.51.100.9", "x-forwarded-for": "203.0.113.7, 198.51.100.9" }),
  );
  assert.notEqual(attacker, victim);
});

test("without the platform address, a spoofed forwarded value still differs once a proxy appends the real address", () => {
  const victim = getRateLimitKey(h({ "x-forwarded-for": "203.0.113.7" }));
  const attacker = getRateLimitKey(h({ "x-forwarded-for": "203.0.113.7, 198.51.100.9" }));
  assert.notEqual(attacker, victim);
});

test("the same visitor keeps the same bucket", () => {
  const a = getRateLimitKey(h({ "cf-connecting-ip": "203.0.113.7", "x-forwarded-for": "203.0.113.7" }));
  const b = getRateLimitKey(h({ "cf-connecting-ip": "203.0.113.7", "x-forwarded-for": " 203.0.113.7 " }));
  assert.equal(a, b);
});
