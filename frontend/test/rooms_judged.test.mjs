import assert from "node:assert/strict";
import { test } from "node:test";
import { viewRaeume8 } from "../src/views8.js";

const dev = (median) => ({ median, p90: median, under_share: median < 0 ? 0.6 : 0, over_share: median > 0 ? 0.9 : 0, samples: 2000 });
const room = (name, median, judged) => ({ id: name, name, climate_entity: `climate.${name}`, deviation: dev(median), judged: { ...dev(judged.median ?? median), window_share: 0, reason: null, ...judged } });

test("Räume nennen den Grund, wenn sie nicht bewertet werden", () => {
  const rooms = [
    room("Bad", 4.5, { reason: "not_heated" }),
    room("Wohnen", 1.1, { reason: "default_target" }),
    room("Balkon", -1.6, { median: 0.4, window_share: 0.6 }),
  ];
  const html = viewRaeume8({ rooms }, {}, {});
  assert.match(html, /warm ohne Heizung/);
  assert.match(html, /kein Soll eingestellt/);
  assert.match(html, /Lüften, nicht gewertet<\/span><span>60 %/);
  assert.match(html, /Alle Räume halten ihr Soll|passt/);
  assert.doesNotMatch(html, /zu kalt \d|zu warm \d/);
});

test("ältere Antworten ohne „judged“ bleiben lesbar", () => {
  const html = viewRaeume8({ rooms: [{ id: "a", name: "A", deviation: dev(-1.6) }] }, {}, {});
  assert.match(html, /zu kalt 60 %/);
});
