# MendAPI

**Dependabot for third-party APIs.**

When API vendors like Stripe, Twilio, or OpenAI ship breaking changes, MendAPI detects the change, rewrites your affected code, verifies the fix with your test suite, and opens a ready-to-merge Pull Request automatically.

## How This MVP Works
1. **Monitor:** Scheduled GitHub Action (or manual dispatch with any breaking-change notice).
2. **Migrate:** `mend_api.py` sends affected code + the breaking change to Groq (`openai/gpt-oss-120b`).
3. **Verify:** Runs `pytest test_app.py` inside the runner before opening a PR.
4. **Ship:** Opens a clean Pull Request with a summary of the migration.

## Demo
Check out the **Actions** tab for the green automated run and the **Pull requests** tab for PR #1 migrating `stripe.Charge.create()` → `stripe.PaymentIntent.create()`.

## Cost to Run MVP
**$0** (GitHub Actions public runner + Groq free tier).
