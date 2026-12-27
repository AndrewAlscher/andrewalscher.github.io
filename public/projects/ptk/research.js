"use strict";

const byId = id => document.getElementById(id);
const dollars = cents => "$" + (cents / 100).toFixed(2);

function read(id, suffix = "") {
  const value = Number(byId(id).value);
  byId(id + "-value").value = value + suffix;
  return value;
}

function price() {
  const total = 50 * read("workers") + 10;
  const cap = read("budget");
  const difference = cap - total;
  byId("price").value = total;
  byId("limit").value = cap;
  const status = difference === 0 ? "Exactly at the limit."
    : dollars(Math.abs(difference)) + (difference > 0 ? " remaining." : " over the limit.");
  byId("cost").value = dollars(total) + " per hour · " + status;
}

function scale() {
  const current = read("replicas");
  const higher = Math.max(read("cpu", "%"), read("memory", "%"));
  const increase = byId("direction").value === "up";
  const blocked = !increase && current > 2 && higher >= 50;
  const proposed = increase ? current + Math.ceil(current / 2) : current - Math.ceil(current / 4);
  const target = blocked ? current : Math.min(6, Math.max(2, proposed));
  let reason;
  if (blocked) {
    reason = "Usage reaches or exceeds 50%.";
  } else if (target === current) {
    reason = increase ? "Already at the maximum." : "Already at the minimum.";
  } else {
    reason = (increase ? "Add " : "Remove ") + Math.abs(target - current) + ".";
  }
  byId("target").value = current + " → " + target + " workers · " + reason;
  const boxes = byId("boxes");
  boxes.replaceChildren();
  for (let i = 1; i <= 6; i++) {
    const box = document.createElement("li");
    box.textContent = i;
    if (i <= target) box.className = "active";
    boxes.append(box);
  }
}

for (const id of ["workers", "budget"]) byId(id).addEventListener("input", price);
for (const id of ["replicas", "direction", "cpu", "memory"]) byId(id).addEventListener("input", scale);
price();
scale();
