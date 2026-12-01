# RecoAssist | Research notes and source trail

## Verified product and domain facts

1. **Masters India - GSTR-2B vs Purchase Register Reconciliation**  
   https://docs.mastersindia.co/masters-india-gst-software/introduction/reconciliation/gstr-2b-vs-purchase-register-reconciliation  
   Public documentation describes reconciliation-job configuration by return period and GSTIN, scheduling, auto-accept rules and tax/taxable-value thresholds. It also describes consolidated, vendor-wise and column-wise reports, plus bulk accept, de-link, remark and force-match actions.

2. **Masters India - IMS vs Purchase Register Reconciliation**  
   https://docs.mastersindia.co/masters-india-gst-software/introduction/reconciliation/ims-vs-purchase-register-reconciliation  
   Documentation describes an IMS vs Purchase Register reconciliation workflow, period and GSTIN configuration, tolerance values, consolidated and vendor-wise reports, and bulk actions.

3. **GST Portal - Viewing Form GSTR-2B FAQs**  
   https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm  
   GSTN describes GSTR-2B as an auto-drafted ITC statement based on information furnished by suppliers and other relevant sources. It is a read-only static statement; recipients cannot add or modify documents in it. The FAQ advises taxpayers to reconcile it with their own records.

4. **GSTN - Matching Offline Tool guide**  
   https://tutorial.gst.gov.in/downloads/matchingtool.pdf  
   The guide describes matching categories including exact, partial, probable, mismatch, unmatched, and records present in one source but not the other. This supports the product decision to consume reconciliation results rather than rebuild the matching engine.

5. **Google AI for Developers - Gemini Interactions API**  
   https://ai.google.dev/gemini-api/docs/interactions-overview  
   The current model documentation lists `gemini-3.5-flash-lite` as an Interactions API-supported model. Structured output and stateless requests are supported capabilities documented for the API.

## Product inference (not customer research)

- Since Masters India already documents matching, reports and bulk actions, a differentiated concept should add value after an exception is identified rather than duplicate existing reconciliation functions.
- The hypothesis is that finance/GST users may need help translating a flagged difference into a clear investigation path and appropriate follow-up.
- This hypothesis is not validated by direct interviews. The persona, frequency of manual investigation, time spent, preferred action and OKR targets are assumptions to validate. Do not describe them as customer findings.

## Prototype boundaries and validation status

- All invoice and vendor records are synthetic.
- A live Gemini request was tested by the user on one synthetic missing-record case using `gemini-3.5-flash-lite`; the screenshot showed 1.8 seconds and 1,007 tokens.
- That first output exposed a GSTIN comparison defect when a GSTR-2B record was absent. The final v1.3 backend now marks GSTIN as `not_comparable` unless both records and both GSTIN values are present. Ten regression/unit tests pass with mocked provider responses. The post-fix live retest remains open.
- No customer interviews, tax-SME review or usability sessions have been completed.
- No Masters India production endpoint, GSTN API, ERP or email provider is connected.
