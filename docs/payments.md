# Taking payments: PayBox and PayPal

Decided by Ronnie on 2026-12-06: supporters pay through **PayBox** (from Israel) and **PayPal** (from
anywhere), both in his own name, never an account in someone else's name. Stripe is not used: it opens
no accounts for Israeli residents.

No amount prints on the site while `show_prices: false` stands in `dedications/dedications.yaml` (Ronnie,
2026-12-09: the prices stay in the file, the pages ask for any amount, and the PayPal links carry none);
what follows about amounts holds once it is set to `true`.

The site is ready: `dedications/dedications.yaml` has a `pay:` block with an empty slot for each link.
While both are empty the dedications page looks as it did, every button an email. Once a link is in:

- a **"Print booklets to give out"** band opens the dedications page: the suggested amounts
  (`suggest:` and `suggest_line:`, from ₪10 a booklet, always "or any amount you want"), each a PayPal
  link with its amount, and a button for each service;
- every item **with a price** shows "Pay with PayBox" and "Pay with PayPal" (the PayPal.me link carries
  the item's amount), and under them "Send us the wording" (an email with the item named in the subject);
- an item **"by arrangement"** (price `null`) keeps its "Write to us" button.

## 1. PayBox for business

What it gives: one personal payment link. It goes in a WhatsApp post, on Facebook, as the site's button,
or as a QR code. The payer pays in the PayBox app (so, people in Israel) and types the amount. PayBox's
page says up to ₪100,000 a year with no clearing fees.

1. If you don't have it yet: the PayBox app on your phone, signed up in your own name.
2. PayBox for business asks for a business file (עוסק פטור or מורשה). An עוסק פטור is opened online:
   https://www.gov.il/he/service/request-open-exempt-dealer-via-internet
3. Sign up for the personal link: https://www.payboxapp.com/paylink (from https://www.payboxapp.com/business).
   It asks for the business details and a short identity check.
4. When approved, PayBox emails the personal link and a button for a website. Copy the link.

## 2. PayPal

What it gives: payment by card or PayPal account from anywhere, paid out to an Israeli bank account.

1. https://www.paypal.com/il/business → sign up for a **business** account in your own name
   (an individual can open one; the business name can be "Sefer Forge").
2. Confirm the email, and link your Israeli bank account. The name on the account must be in English:
   PayPal refuses a Hebrew name.
3. Make a PayPal.me link: https://www.paypal.com/paypalme → choose the name (for example
   `paypal.me/seferforge`). If PayPal.me is not offered on the account, make a payment link instead:
   https://www.paypal.com/il/business/accept-payments/payment-links
4. Withdrawals go to the Israeli bank (from 40 ILS; check the fee page for the cost).

## 3. Putting them on the site

Send Claude the two links (and the prices), or do it yourself:

```yaml
# dedications/dedications.yaml
pay:
  paybox: 'https://...'              # the link PayBox emailed
  paypal: 'https://paypal.me/<name>' # or the PayPal payment link
```

A price is `null` (by arrangement), a number in `currency` (USD), or one per currency, for example
`price: {ILS: 650, USD: 180}`: the Hebrew page shows shekels, the English page dollars, and the PayPal
link asks for that amount. Then:

```bash
python scripts/build-dedications.py
bash scripts/deploy-site.sh
```

The build refuses a link that is not PayBox's or PayPal's, and a price that is not a whole number.

## 4. After a payment

PayBox and PayPal each notify you of the payment; the supporter emails the wording. Print it with the
part. When a part can be taken only once, set its `dedicated:` to the wording as it prints, rebuild and
publish: the item then shows the dedication and takes no more.
