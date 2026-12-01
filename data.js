export const exceptions = [
  {
    id: 'EX-2048',
    vendor: 'Aster Components Pvt Ltd',
    gstin: '07AABCA1234F1Z2',
    prGstin: '07AABCA1234F1Z2',
    gstrGstin: '07AABCA1234F1Z2',
    prInvoice: 'INV-2025-102',
    gstrInvoice: 'INV-2025-120',
    prDate: '17 Oct 2026',
    gstrDate: '17 Oct 2026',
    prTaxable: 125000,
    gstrTaxable: 125000,
    prTax: 22500,
    gstrTax: 22500,
    type: 'Invoice number mismatch',
    status: 'Needs review',
    risk: 'Medium',
    period: 'Oct 2026',
    summary: 'The invoice number differs between the Purchase Register and GSTR-2B. Other supplied fields match in this sample.',
    cause: 'This could be a data-entry or document-number formatting difference. The available data does not establish which record is correct.',
    checks: [
      'Compare both references with the original supplier invoice.',
      'Check whether the supplier uploaded an amended document.',
      'Contact the supplier only after confirming the source document.'
    ],
    email: 'Subject: Clarification required for invoice INV-2025-102\n\nHello,\n\nDuring our GST reconciliation for Oct 2026, we noticed that the invoice number in our Purchase Register (INV-2025-102) differs from the document reflected in GSTR-2B (INV-2025-120). The taxable value and tax amount in the records are the same.\n\nCould you please verify the invoice number reported in your GST return and share the corresponding invoice or amendment details?\n\nThank you.'
  },
  {
    id: 'EX-2091',
    vendor: 'Northstar Logistics Ltd',
    gstin: '27AABCN5678L1Z5',
    prGstin: '27AABCN5678L1Z5',
    gstrGstin: '27AABCN5678L1Z5',
    prInvoice: 'NSL/26/884',
    gstrInvoice: 'NSL/26/884',
    prDate: '08 Oct 2026',
    gstrDate: '08 Oct 2026',
    prTaxable: 50000,
    gstrTaxable: 48000,
    prTax: 9000,
    gstrTax: 8640,
    type: 'Taxable value mismatch',
    status: 'Needs review',
    risk: 'Medium',
    period: 'Oct 2026',
    summary: 'The invoice references and dates match, but the taxable value differs by ₹2,000 and tax differs by ₹360 in this sample.',
    cause: 'Possible explanations include an amendment, credit/debit note, data-entry difference or a difference in the source document. No cause can be confirmed from these fields alone.',
    checks: [
      'Compare the original invoice and any linked credit/debit notes.',
      'Verify whether the Purchase Register includes an amended amount.',
      'Ask the supplier to confirm the value reported, if the source documents still differ.'
    ],
    email: 'Subject: Value clarification required for invoice NSL/26/884\n\nHello,\n\nOur Oct 2026 reconciliation shows a taxable-value difference for invoice NSL/26/884. Our Purchase Register shows ₹50,000, while GSTR-2B reflects ₹48,000. The tax amount differs by ₹360.\n\nCould you please verify the reported value and share any amendment or credit/debit note linked to this invoice?\n\nThank you.'
  },
  {
    id: 'EX-2114',
    vendor: 'Meridian Industrial Supplies',
    gstin: '29AACCM6789P1Z1',
    prGstin: '29AACCM6789P1Z1',
    gstrGstin: 'Not present',
    prInvoice: 'MIS/26-27/119',
    gstrInvoice: 'Not present',
    prDate: '12 Oct 2026',
    gstrDate: 'Not present',
    prTaxable: 86000,
    gstrTaxable: null,
    prTax: 15480,
    gstrTax: null,
    type: 'Missing in GSTR-2B',
    status: 'Vendor follow-up',
    risk: 'High',
    period: 'Oct 2026',
    summary: 'The invoice is present in the Purchase Register sample but no corresponding record is present in the selected GSTR-2B sample.',
    cause: 'The available data cannot establish why the document is absent. It may relate to supplier reporting, timing or an incorrect reference. GSTR-2B is a read-only statement generated from supplier-filed information.',
    checks: [
      'Confirm the supplier GSTIN and invoice details in the source document.',
      'Ask the supplier to verify whether the document was reported in the relevant return period.',
      'Review the next applicable statement and follow the organisation tax policy before any ITC decision.'
    ],
    email: 'Subject: GST reporting confirmation required for MIS/26-27/119\n\nHello,\n\nWe could not locate invoice MIS/26-27/119 in the GSTR-2B data available to us for Oct 2026. Our Purchase Register records the invoice with a taxable value of ₹86,000.\n\nCould you please verify whether this invoice has been reported in the applicable GST return and share the filing or amendment details?\n\nThank you.'
  },
  {
    id: 'EX-2147',
    vendor: 'BluePeak Engineering',
    gstin: '06AABCB9021Q1Z8',
    prGstin: '06AABCB9021Q1Z8',
    gstrGstin: '07AABCB9021Q1Z4',
    prInvoice: 'BPE-4419',
    gstrInvoice: 'BPE-4419',
    prDate: '21 Oct 2026',
    gstrDate: '21 Oct 2026',
    prTaxable: 72500,
    gstrTaxable: 72500,
    prTax: 13050,
    gstrTax: 13050,
    type: 'GSTIN mismatch',
    status: 'Needs review',
    risk: 'High',
    period: 'Oct 2026',
    summary: 'The invoice number, date and values match, but the GSTIN in the source records is different.',
    cause: 'This may indicate a wrong supplier registration in the Purchase Register or a document linked to another registration. The supplied fields are not enough to determine the correct party.',
    checks: [
      'Verify the GSTIN on the original tax invoice.',
      'Check the supplier master and applicable business registration.',
      'Escalate to the tax owner before changing master or reconciliation data.'
    ],
    email: 'Subject: Supplier GSTIN confirmation for invoice BPE-4419\n\nHello,\n\nWe are reviewing invoice BPE-4419 for Oct 2026 and need confirmation of the supplier GSTIN printed on the original tax invoice. Our records show a difference between the supplier registration details.\n\nPlease share the invoice copy and confirm the applicable GSTIN for this transaction.\n\nThank you.'
  },
  {
    id: 'EX-2170',
    vendor: 'Cedar Office Systems',
    gstin: '09AACCC4356M1Z9',
    prGstin: '09AACCC4356M1Z9',
    gstrGstin: '09AACCC4356M1Z9',
    prInvoice: 'COS/1042',
    gstrInvoice: 'COS/1042',
    prDate: '05 Oct 2026',
    gstrDate: '06 Oct 2026',
    prTaxable: 18500,
    gstrTaxable: 18500,
    prTax: 3330,
    gstrTax: 3330,
    type: 'Invoice date mismatch',
    status: 'Needs review',
    risk: 'Low',
    period: 'Oct 2026',
    summary: 'Invoice number, taxable value and tax amount match. The invoice date differs by one day.',
    cause: 'This may be a date-entry issue or a difference between invoice date and date captured in the source system. The original invoice is needed to verify.',
    checks: [
      'Check the invoice date printed on the supplier document.',
      'Review the date captured in the Purchase Register.',
      'Use configured date-tolerance rules only where the organisation has approved them.'
    ],
    email: 'Subject: Invoice date confirmation for COS/1042\n\nHello,\n\nCould you please confirm the invoice date for COS/1042? Our Purchase Register records 05 Oct 2026, while the GSTR-2B record reflects 06 Oct 2026. Other values in the sample appear to match.\n\nPlease confirm the date shown on the original invoice.\n\nThank you.'
  },
  {
    id: 'EX-2193',
    vendor: 'Aster Components Pvt Ltd',
    gstin: '07AABCA1234F1Z2',
    prGstin: '07AABCA1234F1Z2',
    gstrGstin: '07AABCA1234F1Z2',
    prInvoice: 'INV-2025-118',
    gstrInvoice: 'INV-2025-118',
    prDate: '26 Oct 2026',
    gstrDate: '26 Oct 2026',
    prTaxable: 34000,
    gstrTaxable: 34000,
    prTax: 6120,
    gstrTax: 5940,
    type: 'Tax amount mismatch',
    status: 'Needs review',
    risk: 'Medium',
    period: 'Oct 2026',
    summary: 'The invoice number, date and taxable value match. The tax amount differs by ₹180.',
    cause: 'A rate, rounding or source-data difference may explain the variance. The correct treatment cannot be inferred without invoice and tax details.',
    checks: [
      'Verify the tax rate and tax breakup on the original invoice.',
      'Check whether a rounding or amendment entry exists.',
      'Route to the tax reviewer if the source documents do not explain the difference.'
    ],
    email: 'Subject: Tax amount clarification for invoice INV-2025-118\n\nHello,\n\nOur Oct 2026 reconciliation shows a tax amount difference of ₹180 for invoice INV-2025-118. The invoice number, date and taxable value appear to match.\n\nCould you please confirm the tax breakup and share any relevant amendment details?\n\nThank you.'
  }
];

export function formatINR(value) {
  if (value === null || value === undefined) return '—';
  return new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 0 }).format(value);
}

export function getExplanation(record) {
  return {
    headline: record.type,
    summary: record.summary,
    cause: record.cause,
    confidence: record.id === 'EX-2114' || record.id === 'EX-2147' ? 'Low' : 'Medium',
    confidenceNote: 'Confidence reflects how much the supplied fields support an explanation, not tax eligibility or legal certainty.',
    checks: record.checks,
    evidence: [
      { label: 'Purchase Register', gstin: record.prGstin || record.gstin, invoice: record.prInvoice, date: record.prDate, taxable: formatINR(record.prTaxable), tax: formatINR(record.prTax) },
      { label: 'GSTR-2B', gstin: record.gstrGstin || record.gstin, invoice: record.gstrInvoice, date: record.gstrDate, taxable: formatINR(record.gstrTaxable), tax: formatINR(record.gstrTax) }
    ],
    disclaimer: 'AI-generated assistance for investigation only. Verify against source documents and your organisation tax policy. No ITC eligibility or filing decision is made.'
  };
}
