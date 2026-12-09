# Method

MecCog Step 1 submission.

- **Team:** 4936745
- **Hypothesis:** H2. In some types of non-Alzheimer's, non-aged human brain cells, for example astrocytes, APOE4 causes impaired ARF6-related recycling of receptors between the cell surface and the endosome, compared with APOE3.
- **Submission date:** 2026-12-09

This submission was made during a timed university exam (CSC493, KMUTT), with about one hour available for the spreadsheet. It is a small, honest starting set (2 papers, 6 findings), not an exhaustive search.

---

## 1. Who did the work

A person and an agent (**both**).

- **Agent (Claude):** chose hypothesis H2, searched the web for papers, read the full texts through a web-fetch tool, extracted the findings and filled in the template with a short Python script (`build_h2.py`).
- **Person (Prin Phakanon, team leader):** registered for the challenge, downloaded the template and README template, ran the validator on the submission page and published this README.

## 2. Model and version

- claude-opus-5-5 (Anthropic), run in the Claude app with web search, web fetch and a cloud Python sandbox.

## 3. How papers were found

- Started from the H2 starting reference on the hypotheses page: Rawat et al., J Neurosci 2019 (PMID 31641056).
- Web searches:
  - "Rawat 2019 J Neurosci ApoE4 alters ABCA1 membrane trafficking in astrocytes ARF6 PMC"
  - "Chen Durakoglugil Xian Herz 2010 PNAS ApoE4 reduces glutamate receptor function selectively impairing ApoE receptor recycling"
- A search for the MecCog hypotheses page also led to the Herz-lab recycling work (Xian et al., eLife 2018, PMID 30375977). This paper was not used here because it is the starting reference for H4.
- **Searches that failed:** a direct query to the Europe PMC REST API was blocked by the sandbox network, so no systematic PubMed or Europe PMC query was run. Citation snowballing was not done.

## 4. How full text was obtained

- Both papers are open access on PubMed Central: Rawat 2019 (PMC6880458) and Chen 2010 (PMC2900641). They were read with a web-fetch tool, which returns the page text through a summarising model.
- The quote for P2.F1 is taken from the PubMed abstract.
- 0 of 2 papers were unreachable. However, the separate Figure 2 legend page of Rawat 2019 could not be fetched (see section 6).

## 5. What a human checked

- A human ran the validator on the submission page.
- The agent cross-checked the Rawat 2019 quotes against two independent fetches of the page and against the organizers' example spreadsheet, which quotes the same paper.
- **No human has yet checked every quote, P value and sample size against the PDFs.** Because quotes came through a summarising fetch tool, they should be treated as unverified until checked.

## 6. Anything else

- **Relevance to H2:** P1 (Rawat 2019) is the most relevant, because it links APOE4 to ARF6 and to ABCA1 recycling in astrocytes. P2 (Chen 2010) shows an APOE4-specific receptor recycling block in neurons, but does not test ARF6, so it has lower relevance scores.
- **Statistics:**
  - Where a legend defines significance stars, the inequality is recorded with `visual_only`.
  - Where several star levels appear and it is unclear which applies to the APOE4 comparison, the P value is `N/A` with `ambiguous_panel`.
- **Known uncertainty:** for P1.F3 (Fig 2A–D), our fetch reported `***p < 0.001` and no n, while the organizers' example sheet gives n = 3 and no P value. We could not open the legend directly to resolve this.
- **Missing evidence:** no contradicting or null finding was found in the time available. This reflects the small search, not evidence that none exists.

---

## Code and prompts

`build_h2.py` fills the official `submission_template.xlsx` with the findings listed in it. Usage:

`python build_h2.py submission_template.xlsx H2_submission_4936745.xlsx`

The script leaves Method URL and Commit SHA as N/A. These two cells were filled in by hand after this repository was published.

No other code was used. The agent's searches are listed in section 3.
