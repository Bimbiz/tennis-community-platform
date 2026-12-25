# Literature Review: Search Method, Corrections and Swiss-System Sources

**Task:** ATC-37 (PA2), supervisor feedback of 25 December 2026 (points 1 and 2)  
**Status:** addendum to `CriticalLiteratureReview.pdf` and `literature-analysis-table.xlsx`. The PDF will be regenerated with these changes; until then this file is the current version of the affected parts.

## 1. How the sources were selected

**Search tools.** Google Scholar was the main search engine. ChatGPT (OpenAI) and Claude (Anthropic) were used to suggest search keywords and candidate publications. No source was included on the AI tools' word alone: the team checked every reference by its DOI or URL. The three Swiss-system sources in section 3 were found in December 2026 with Claude; the team then read their abstracts and checked the references.

**Search terms (recovered in December 2026 from the team's browser history and from memory, because the original searches were not logged).** Combinations of: "tennis rating", "Elo", "Glicko", "Universal Tennis Rating", "World Tennis Number", "rating system validation", "paired comparison", "sports recommender system", "context-aware recommender", "tournament design", "sports timetabling", "Swiss system", "sport app", "fitness app adoption".

**Inclusion criteria.**

1. Peer-reviewed journal article, conference paper or recognised preprint (a preprint only if no published version exists).
2. Published 2022 to 2026, except foundational works that the later literature builds on (Glickman 2001).
3. Directly relevant to one of the review themes: rating and skill estimation, validation of tennis ratings, opponent and partner matching, tournament design and pairing, mobile sports platforms.
4. Written in English, with a verifiable DOI or stable URL.

**Exclusion criteria.** Blog posts, vendor pages and news articles (used only in the existing-systems comparison, not in the literature review); betting and pure machine-learning prediction studies that do not discuss rating systems; references that could not be verified.

**Limitation.** The number of records found and screened at each step was not logged during the original search (September to October 2026), so a full screening flow diagram cannot be given. Searches from December 2026 onwards are logged in `docs/ai-log.md` and in this file.

## 2. Correction to source [8]

In the review, the analysis table and the PA1 report, the figures of 73.9% (UTR) and 70.4% (WTN) from Mayew and Mayew [8] were described as the share of correctly predicted winners. The article calls them "classification accuracy", but they are AUC values: the area under the ROC curve of a logistic regression on the rating difference. AUC measures discrimination across all probability thresholds and is not the same as winner prediction accuracy.

**Corrected wording (review, section III):** "Mayew and Mayew [8] analysed 1,532 matches played by 870 participants at the 2022 USTA Junior National Championships. Using logistic regression on the rating difference, they report an AUC of 73.9% for UTR and 70.4% for WTN (the article calls this classification accuracy); both exceeded chance, but the difference between the two systems was not statistically significant."

The analysis table (row [8], column "Main findings") and the PA1 report (section 3 and Appendix A) have been corrected in the repository. Our own evaluation plan now reports AUC alongside winner accuracy, so that results can be compared with [8].

## 3. Additional sources on the Swiss system

The project uses the Swiss-style system as its first competition format (FR-25), but the review only covered tournament design in general [14] to [17]. Three studies on the Swiss system itself are added.

| Ref. | Publication | Method | Main finding | Implication for the project |
|---|---|---|---|---|
| [22] | Sziklai, Biró and Csató, "The efficacy of tournament designs", Computers and Operations Research, 2022 | Monte Carlo simulation of knockout, round-robin group stages and Swiss-system formats under six winning-probability models | The Swiss system ranked participants most accurately of all compared designs, especially when the whole ranking matters, not only the winner | Supports choosing the Swiss system for amateur events where every player should get a fair final position, not only the winner |
| [23] | Sauer, Cseh and Lenzner, "Improving ranking quality and fairness in Swiss-system chess tournaments", Journal of Quantitative Analysis in Sports, 2024 | Pairing rules enforced by maximum weight matchings in a graph; large simulation study compared with the official FIDE pairing | The pairing mechanism strongly affects ranking quality; their matching-based mechanism produced fairer pairings and rankings closer to true strength than the official rules | Implement pairing as a matching problem (players in the same score group, no repeated opponents, penalties for rating gaps) rather than a simple sorted list; test ranking quality in the simulation script |
| [24] | Csató and Krumer, "Swiss-system chess tournaments and unfairness", Annals of Operations Research, 2026 | Empirical analysis of 28 prestigious Swiss-system chess tournaments | Players who received one extra game with the first-move advantage scored significantly more points; with an odd number of rounds this advantage cannot be balanced | Tennis has no colour advantage, but byes create a similar imbalance with an odd number of players; give at most one bye per player, prefer an even number of rounds, and record byes in the standings |

**Synthesis.** Simulation evidence [22] supports the Swiss system as an accurate format for small events, but [23] and [24] show that its fairness depends on the details: how pairs are formed and how unavoidable imbalances (colour in chess, byes in our case) are distributed. These details become requirements for the pairing module: no repeated opponents (already FR-25), at most one bye per player (FR-25), and a ranking-quality check in the simulation script (task E15).

## References (added)

[22] B. R. Sziklai, P. Biró, and L. Csató, "The efficacy of tournament designs," *Comput. Oper. Res.*, vol. 144, Art. no. 105821, 2022, doi: 10.1016/j.cor.2022.105821.

[23] P. Sauer, Á. Cseh, and P. Lenzner, "Improving ranking quality and fairness in Swiss-system chess tournaments," *J. Quant. Anal. Sports*, vol. 20, no. 2, pp. 127-146, 2024, doi: 10.1515/jqas-2022-0090.

[24] L. Csató and A. Krumer, "Swiss-system chess tournaments and unfairness," *Ann. Oper. Res.*, 2026, doi: 10.1007/s10479-026-07412-6.
