# Literature Review: Search Method, Corrections and Swiss-System Sources

**Task:** ATC-37 (PA2), supervisor feedback of 25 December 2026 (points 1 and 2)  
**Status:** addendum to `CriticalLiteratureReview.pdf` and `literature-analysis-table.xlsx`. The PDF will be regenerated with these changes; until then this file is the current version of the affected parts.

## 1. How the sources were selected

**Search tools.** Google Scholar was the main search engine. ChatGPT (OpenAI) and Claude (Anthropic) were used to suggest search keywords and candidate publications. No source was included on the AI tools' word alone: the team checked every reference by its DOI or URL. The three Swiss-system sources in section 3 were found in December 2026 with Claude; the team then read their abstracts and checked the references. The summaries in section 3 were drafted with Claude from the full texts.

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
| [22] | Sziklai, Biró and Csató, "The efficacy of tournament designs", Computers and Operations Research, 2022 | Monte Carlo simulation of knockout, group-based, round-robin and Swiss formats with 32 players under six models of winning probabilities; one model uses Elo data of a professional tennis event | With the same number of matches, the Swiss system ranks all participants more accurately than knockout and group-based formats. If only the winner matters, simpler formats can be about as good | Supports the Swiss system for amateur events where every player should get a fair final position, not only the winner |
| [23] | Sauer, Cseh and Lenzner, "Improving ranking quality and fairness in Swiss-system chess tournaments", Journal of Quantitative Analysis in Sports, 2024 | Pairing by maximum weight matching; simulations compare five pairing systems with the official FIDE pairing | The choice of opponents inside a group of equal points strongly affects the final ranking. Pairing strong with weak players of the group (Burstein) gave the best ranking, pairing neighbours (Monrad) the worst | Our prototype pairs neighbours, see the note below. The bye rule in the paper (lowest-ranked player without a previous bye) is the same as ours (FR-25) |
| [24] | Csató and Krumer, "Swiss-system chess tournaments and unfairness", Annals of Operations Research, 2026 | Statistical matching on 2,372 player results from 28 elite chess tournaments with an odd number of rounds | Players with one more game with the white pieces scored about 0.35 points more on average, and about 0.57 points more in tournaments with 11 rounds. The authors present this as an adjusted association, not a proven causal effect | Tennis has no colour advantage. Our own conclusion by analogy: a bye is also an unequal condition, so each player gets at most one, and byes are recorded in the standings |

**What this means for our pairing rule.** FR-25 pairs players by points and then by rating. It does not say which players of equal points meet. The prototype takes the closest one, which corresponds to the Monrad system in [23]. This gives even matches, which is what amateurs look for, but according to [23] it is the weakest option for the accuracy of the final ranking. The simulations in [23] use chess and mostly 32 players, so the result may differ for our events of 7 to 12 players. We keep the current rule for the prototype and compare it with the alternatives (Dutch, Burstein) in the simulation script (task E15) before the final version.

**Synthesis.** Simulation evidence [22] supports the Swiss system as an accurate format when all participants have to be ranked. Studies [23] and [24] show that the details matter: how opponents are chosen among players with equal points, and how unavoidable imbalances are distributed. For the pairing module this means no repeated opponents and at most one bye per player (both already in FR-25), and a deliberate choice between even matches and ranking accuracy.

## References (added)

[22] B. R. Sziklai, P. Biró, and L. Csató, "The efficacy of tournament designs," *Comput. Oper. Res.*, vol. 144, Art. no. 105821, 2022, doi: 10.1016/j.cor.2022.105821.

[23] P. Sauer, Á. Cseh, and P. Lenzner, "Improving ranking quality and fairness in Swiss-system chess tournaments," *J. Quant. Anal. Sports*, vol. 20, no. 2, pp. 127-146, 2024, doi: 10.1515/jqas-2022-0090.

[24] L. Csató and A. Krumer, "Swiss-system chess tournaments and unfairness," *Ann. Oper. Res.*, 2026, doi: 10.1007/s10479-026-07412-6.
