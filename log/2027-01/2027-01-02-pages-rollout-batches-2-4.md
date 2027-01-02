# 2027-01-02 — Pages rollout: batches 2, 3 and 4

## What I did

Fifteen more landing pages, each its own design, each reading 52 checks · 0 failed in
`tools/verify.py`:

- batch 2 — datacmp, dayflow, docx2md, envx, imgkit
- batch 3 — invoix, iotrap, mediaforge, meetnote, nexdir
- batch 4 — pdfx, pubz, renamx, restx, signdoc

Every one carries the house support block, the portrait, the UPI QR, a favicon and the six local
badge SVGs; the README got its `**Page:**` line. Twenty of the 41 repos now have a landing page.

## Owner side

Pages is on for all 41 (main /docs). The Website field in About is set on 9 repos and still empty
on 32; the API refuses that write (403), so the links went to the owner by hand.

## Evidence

    docs/index.html in the 15 repos above
    tools/verify.py <repo>  ->  52 checks · 0 failed

## Still open

Batches 5–8 (skycast, snipr, vclip, xtr, ghostterm | netguard, containr, clintrix, homeo-suite,
omnishell | apvm, wvm, noor, tp-radio, the-elder-crypts | droidctl, drvscan, jetcopy, pkgwatch,
portlock, traymini), the-elder-crypts demo page, the Linux track, screenshots.
