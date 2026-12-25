#!/usr/bin/env node
"use strict";

// Inspect actual consent-gated analytics click handler without network calls.
// A mailto click is not a sent email or a qualified sales lead.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const source = fs.readFileSync("docs/assets/javascripts/analytics-events.js", "utf8");
const events = [];
const handlers = {};
const origin = "https://siggeardrive.github.io";
const location = {
  href: origin + "/SigGear-product-docs/custom-engineering/",
  hostname: "siggeardrive.github.io",
  pathname: "/SigGear-product-docs/custom-engineering/",
  search: ""
};
const window = {
  dataLayer: [],
  location,
  sessionStorage: {getItem: () => null, setItem: () => {}, removeItem: () => {}},
  gtag: (type, name, params) => events.push({type, name, params})
};
const document = {
  readyState: "loading",
  referrer: "",
  addEventListener: (name, handler) => {handlers[name] = handler;}
};
vm.runInNewContext(source, {window,document,URL,URLSearchParams}, {filename:"analytics-events.js"});
assert.equal(typeof handlers.click, "function");

function click(subject, path) {
  events.length = 0;
  location.pathname = "/SigGear-product-docs/" + (path || "custom-engineering/") ;
  location.href = origin + location.pathname;
  const href = "mailto:luffy@siggear.com" + (subject == null ? "" :
    "?subject=" + encodeURIComponent(subject));
  const anchor = {getAttribute: key => key === "href" ? href : null, textContent: "Discuss Project"};
  handlers.click({target: {closest: target => target === "a" ? anchor : null}});
  return events.slice();
}

function requireIntent(subject, expectedType, expectedSpecializedEvent) {
  const observed = click(subject);
  assert.equal(observed.length, expectedSpecializedEvent ? 2 : 1, subject);
  const base = observed.filter(x => x.name === "email_click");
  assert.equal(base.length, 1);
  assert.equal(base[0].params.inquiry_type, expectedType, subject);
  assert.equal(base[0].params.contact_method, "email");
  if (expectedSpecializedEvent) {
    const specialized = observed.filter(x => x.name === expectedSpecializedEvent);
    assert.equal(specialized.length, 1, subject);
    assert.equal(specialized[0].params.inquiry_type, expectedType);
  }
  // Never send free-text subject, recipient, raw URL or customer details.
  for (const event of observed) {
    assert.deepEqual(Object.keys(event.params).sort(),
      ["contact_method","inquiry_application","inquiry_model","inquiry_type","page_path","send_to"].sort());
    assert.equal(event.params.send_to, "G-Q14K9BLGK4");
  }
  return observed;
}
requireIntent("Custom Robot Joint R&D Review", "joint_rd", "oem_engineering_inquiry_click");
requireIntent("Custom Robot Joint Engineering Review", "joint_rd", "oem_engineering_inquiry_click");
requireIntent("Robot Joint DFM and OEM Review", "joint_dfm_oem", "oem_engineering_inquiry_click");
requireIntent("Custom Planetary Gearbox Engineering Review", "custom_planetary_oem", "oem_engineering_inquiry_click");
requireIntent("Custom Precision Gear Inquiry", "precision_gear_oem", "oem_engineering_inquiry_click");
requireIntent("SigGear Custom Industry Project", "industry_oem", "oem_engineering_inquiry_click");
requireIntent("12P Planetary Gearbox Inquiry", "planetary_general", "planetary_inquiry_click");
requireIntent("Motor + Gearbox Review", "motor_gearbox", "planetary_inquiry_click");
requireIntent("Pruning Gearhead Review", "application_review", "planetary_inquiry_click");
requireIntent(null, "general_email", null);

// If consent-gated GA4 is unavailable, links still work and no analytics fires.
window.dataLayer = undefined;
assert.equal(click("Custom Robot Joint R&D Review").length, 0);

console.log("PASS: five OEM inquiry intent categories, legacy planetary events, privacy and consent gate");
