function add(a, b) { return a + b; }
function subtract(a, b) { return a - b; }
function multiply(a, b) { return a * b; }
function divide(a, b) {
  if (b === 0) {
    return "Cannot divide by zero";
  }
  return a / b;
}

function calculate(operation) {
  const first = document.getElementById("num1").value;
  const second = document.getElementById("num2").value;
  const output = document.getElementById("result");

  if (first === "" || second === "") {
    output.textContent = "Please enter both numbers";
    return;
  }
  output.textContent = "Result: " + operation(Number(first), Number(second));
}

document.getElementById("addBtn").addEventListener("click", () => calculate(add));
document.getElementById("subBtn").addEventListener("click", () => calculate(subtract));
document.getElementById("mulBtn").addEventListener("click", () => calculate(multiply));
document.getElementById("divBtn").addEventListener("click", () => calculate(divide));