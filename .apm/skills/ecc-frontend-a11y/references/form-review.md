# Accessible form review

An address form has a visible label, a help hint and an inline error. Keep the native input and connect the label with its matching ID. When validation fails, set `aria-invalid="true"` and associate the rendered error with the field using `aria-describedby` alongside the help hint. Clear the invalid state when the field is valid.

For a multi-field submission failure, assess whether a visible error summary with links to invalid fields helps users recover. Verify that a keyboard user can find, correct and submit the form, and that a screen reader communicates the field name, error and any relevant status update. Test valid and invalid submission, including repeated errors. Record the browser and assistive technology used.

Check widget behaviour against the [WAI-ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) and the project's selected accessibility criteria.
