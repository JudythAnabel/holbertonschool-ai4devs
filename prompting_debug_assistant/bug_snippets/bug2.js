#!/usr/bin/node
// Shopping cart total: the prices come from a comma-separated string,
// like the value of a form field or a line in a CSV file.

function cartTotal (priceList) {
  const prices = priceList.split(',');
  let total = 0;

  for (const price of prices) {
    total = total + price;
  }

  return total;
}

function formatTotal (priceList) {
  return `Total: $${cartTotal(priceList)}`;
}

console.log(formatTotal('19.99,5.01,10'));
// Expected: Total: $35
console.log(formatTotal('3,4'));
// Expected: Total: $7
