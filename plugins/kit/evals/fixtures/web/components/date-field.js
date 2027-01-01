// <date-field name="start" label="Start" min="2026-01-01" required></date-field>
// Submits YYYY-MM-DD with the form and refuses days when the office is closed.
import { isClosed } from "./calendar.js";

class DateField extends HTMLElement {
  static formAssociated = true;

  constructor() {
    super();
    this.internals = this.attachInternals();
  }

  connectedCallback() {
    const label = document.createElement("label");
    label.textContent = this.getAttribute("label") ?? "Date";
    this.input = document.createElement("input");
    this.input.type = "date";
    this.input.min = this.getAttribute("min") ?? "";
    this.input.required = this.hasAttribute("required");
    this.input.addEventListener("input", () => this.update());
    label.append(" ", this.input);
    this.append(label);
    this.update();
  }

  update() {
    const { value, validity, validationMessage } = this.input;
    this.internals.setFormValue(value);
    if (value && isClosed(value)) {
      this.internals.setValidity({ customError: true }, "The office is closed that day", this.input);
    } else {
      this.internals.setValidity(validity, validationMessage, this.input);
    }
  }
}

customElements.define("date-field", DateField);
