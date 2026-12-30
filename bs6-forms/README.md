# Bootstrap 6 Forms — 10 Free Form Templates

Bootstrap 6 forms by [uiCookies](https://uicookies.com/bootstrap-6-form-templates/): ten layouts, each in its own folder. They are built on Bootstrap 6.0.0-alpha.2, a pre-release, which is included in `assets/vendor/bootstrap6`.

| Set | Contents |
|---|---|
| `01-stacked` | Contact form in one column: name, email, message, consent. |
| `02-split` | Sign-up form beside a gradient offer panel, with team size as a Combobox. |
| `03-stepper` | Three steps in one form with the Stepper, a multi-select Combobox and a Datepicker. |
| `04-toolbar` | Search and filter bar whose active filters show as removable chips. |
| `05-booking` | Appointment form: service, Datepicker, time slots, reminder switch. |
| `06-strength` | Sign-up form with the password Strength meter. |
| `07-otp` | Six-digit verification code with the OTP input. |
| `08-chips` | Tag and interest picker: Comboboxes that turn words into chips. |
| `09-range` | Quote calculator: three Range sliders and a running estimate. |
| `10-floating` | Billing form with floating labels and a native select. |

## Use

Open the form you want and copy three things: the markup between the `<!-- snippet:html -->` markers, the `<style data-snippet>` block and the `<script type="module" data-snippet>` block. Load Bootstrap 6's CSS, and its JavaScript as an ES module for Combobox, Datepicker, OTP input, Strength and Range. The files in `assets/css` and `assets/js` only draw the demo page around the form.

Each form posts to `action="#"`. Point it at your own endpoint and check every value again on the server.

## Licence

Free for personal and commercial projects. Attribution is optional but always welcome. See https://uicookies.com/license/
