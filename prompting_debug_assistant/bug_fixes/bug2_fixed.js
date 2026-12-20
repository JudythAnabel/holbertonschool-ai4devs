#!/usr/bin/node
// Shopping cart total (fixed): each price is converted to a number before adding.
const assert = require('assert');

function cartTotal (priceList) {
  const prices = priceList.split(',');
  let total = 0;

  for (const price of prices) {
    total = total + Number(price);
  }

  return total;
}

function formatTotal (priceList) {
  return `Total: $${cartTotal(priceList)}`;
}

console.log(formatTotal('19.99,5.01,10'));
console.log(formatTotal('3,4'));
console.log(formatTotal('0.5,0.25'));

assert.strictEqual(cartTotal('19.99,5.01,10'), 35);
assert.strictEqual(cartTotal('3,4'), 7);
assert.strictEqual(cartTotal('0.5,0.25'), 0.75);
console.log('All tests passed');
