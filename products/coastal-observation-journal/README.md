# Coastal Observation Journal — Product Candidate 01

**Format:** three-page A4 worksheet; editable HTML source, with a separate PDF review draft  
**Audience:** product-specific audience definition pending. The wider catalogue contains different products for different audiences; this journal must not be marketed as a universal, one-size-fits-all resource.  
**Use:** record what can be observed safely from a lawful, stable location. This is an observation activity, not a survival, foraging, fishing, medical, tide/weather or navigation guide.

## Brand placement

- **Master identity:** Confluence Helix.
- **Publishing label and product source of truth:** Blue-Sea-Print-Core.
- **Product:** Coastal Observation Journal.
- Fin and Nik are part of the wider recurring character system, but are not automatically inserted into this journal. Add them only if a defined learning purpose and audience test support their use.
- The Scouts movement is an educational inspiration for the broader system, not an affiliation. This product is independently developed and must not imply endorsement or institutional association with any Scout organisation.

See [Brand and Educational Positioning](../../../docs/BRAND_AND_EDUCATIONAL_POSITIONING.md).

## Files and production status

- `coastal-observation-journal.html` — editable three-page worksheet source.
- `LEARNING_SPEC.md` — learning outcomes, sequence, differentiation, assessment and pilot questions.
- `PROVENANCE.md` — current creator, family-feedback, AI-tool and third-party-material account, with unresolved verification items.
- This README — product scope, production status, use boundaries and release checklist.
- **PDF review draft v0.1:** generated separately with ReportLab and previously checked by the user on an Oppo Android phone. It is not stored in this repository, and its exact generator source and dependency instructions are not yet part of the repository. It is a review artifact, not a reproducible repository release.

## PDF production

The HTML file is the retained source of truth. The repository now has a pinned, local build path using Playwright Chromium; the PDF is rendered from that HTML rather than maintained as a second hand-edited document.

From the repository root:

```bash
python -m pip install -r products/coastal-observation-journal/requirements-build.txt
python -m playwright install chromium
python products/coastal-observation-journal/build_pdf.py
```

The command writes `products/coastal-observation-journal/build/coastal-observation-journal.pdf` and a sidecar `coastal-observation-journal.manifest.json`. The build checks that the source has exactly three page sections, contains no external linked resources, and renders to exactly three A4 PDF pages. The manifest records source and PDF SHA-256 checksums, file size, page dimensions and tool versions. Build output is ignored by Git and is not automatically published or uploaded. A GitHub Actions workflow runs the same build and validation on relevant changes.

The earlier PDF v0.1 was generated separately using ReportLab. It remains a historical review artifact, not the controlled production output. Its layout is not assumed to match the current HTML.

The earlier PDF review was reported as opening on an Oppo Android phone. This is historical user-reported device evidence, not a current independent test. Physical printer output has not been verified. Phone viewing alone does not pass print QA.

## Learning design

The current worksheet supports careful observation, recording, uncertainty and reflection. The HTML has been updated to make the learning objective, observation-versus-interpretation distinction, evidence status, repeat observation, self-check and transfer prompt more explicit.

- [Learning specification](LEARNING_SPEC.md) — intended outcomes, page-by-page learning sequence, differentiation and assessment.
- [Repository learning delivery standard](../../../docs/LEARNING_DELIVERY_STANDARD.md) — reusable design, presentation, technical, assessment and release gates.

The learner age range, reading/language profile and intended delivery context for this specific edition are not yet confirmed. Define them before a learner pilot or public listing. Do not infer a single audience for the whole product family.

## Boundaries

Observe from a stable place above the waterline. Do not enter water, climb rocks, approach wildlife, touch unknown organisms, collect specimens, or go beyond barriers for this worksheet. Follow local access rules and posted warnings. Stop if weather, waves, tides, visibility or footing make the location unsafe. Children should remain with a responsible adult.

This worksheet does not provide species identification, foraging, fishing, swimming, medical, weather, tide, navigation, first-aid, emergency or survival advice.

## Rights, provenance and release

The current provenance account identifies you as the primary creator, with your wife and children contributing through discussion, feedback and testing only. They did not create text, illustrations, photographs or design assets included in the current journal. AI tools assisted drafting/refinement and production; the known tool list and remaining uncertainties are in [PROVENANCE.md](PROVENANCE.md).

**Commercial clearance is not established.** “No known copied material” is the current account, not an independently completed source and asset audit. The exact tool-to-output mapping, generated assets (if any), tool terms applicable at creation, source references and final permitted uses still need review.

Production may continue while provenance is recorded. Do not sell, license, publish as commercially cleared or distribute for commercial use until the final rights review is complete.

## Release checklist

- [ ] Confirm the audience, age/reading range, language(s) and delivery context for this edition.
- [ ] Reconcile HTML and PDF content against the learning specification.
- [ ] Add and test a reproducible A4 PDF generator/build workflow in the repository.
- [ ] Verify page breaks, margins, contrast and writing space on Android and in actual print output or an equivalent verified print test.
- [ ] Complete the product-specific source, asset, AI-tool terms and rights review documented in `PROVENANCE.md`.
- [ ] Complete appropriate safety/content review and, when feasible, a learner/educator pilot.
- [ ] Add version, changelog, preview, licence/terms, release manifest and checksums.
- [ ] Obtain a real buyer, educator or distribution-partner validation signal before treating demand as established.

Until the relevant checks are completed, this remains a product candidate/review draft and must not be represented as commercially cleared, field-tested or educationally validated.
