# Blank ratings change what a requirements review can conclude

The current author-linked release supports a close numerical reproduction of the paper's additive overall-rating model, with differences that need to remain visible. The extension examines those differences through finite-cohort bounds, rather than assigning a convenient value to a blank response.

## Reproduction on the released files

| Released survey | Rows | IDs | Observed overall ratings | Blank overall ratings | Local ML likelihood ratio |
|---|---:|---:|---:|---:|---:|
| Man-in-the-middle | 692 | 173 | 685 | 7 | 142.17525 |
| Packet sniffing | 464 | 116 | 283 | 181 | 20.44022 |

The likelihood-ratio statistics round to the paper's 142.2 and 20.4. All six ML/REML coefficient and likelihood comparisons pass against an independently implemented MixedLM fit. Block covariance calculations also agree with a dense matrix calculation at three fixed variance ratios.

This is not an exact reconstruction of every paper or archived-script result. The paper reports 174 first-survey participants, while the current CSV contains 173 IDs. The example script's displayed coefficient output has 687 observations across 174 IDs; the current complete-case fit uses 685 observations. Its packet-sniffing likelihood ratio is 19.822, whereas the paper and current data give approximately 20.4. The codebook/version relationship remains unresolved. No inputs were changed to force agreement, and no author error is inferred from these differences.

## The new completion-bound analysis

Primary contrast: public Wi-Fi minus employer-network proportion rated inadequate, within the first survey's released 173-ID cohort. The same participants rated both networks. An observed overall rating fixes the inadequacy indicator; a blank can correspond to either indicator value.

The contrast ranges from **72/173 to 77/173**, or **41.62 to 44.51 percentage points**, over every allowed blank completion. Its sign stays positive. The complete-pair comparison is 74/168, or 44.05 points; its separate participant-bootstrap illustration spans 35.71 to 52.38 points. These quantities describe different uncertainties and different denominators. The completion range is not a confidence interval.

In the packet-sniffing survey, the same finite-cohort contrast ranges from **−35/116 to 79/116**, or **−30.17 to 68.10 points**. Only 33 complete pairs contribute to the observed inadequacy comparison, all with a zero difference. Their percentile bootstrap degenerates to [0,0]; it cannot certify zero population uncertainty or resolve the unknown responses. The finite-cohort completion bounds permit both directions.

All three network comparisons for both threats are retained. Numeric −1/0/+1 rating-difference bounds are reported separately from inadequacy-indicator bounds. The website exposes every possible vignette cell, including empty compositions. A requirement combination with no released responses is a data gap, not a zero effect.

These results concern historical perceived adequacy. They do not estimate actual exploit risk, prove a configuration safe, or establish that one missingness mechanism is correct. The sample and 2015 instrument do not justify current security configuration advice. Different contrast endpoints are individually sharp and need not be jointly attainable.

## Verification and application

The analysis plan was fixed at commit 6f35698 after reading the paper, archived example output and an initial CSV preview. It is not an outcome-blind preregistration. The runner and original checkers were frozen at ff3bb76; first results were retained at 7cf3ab9. Fresh computation from unchanged inputs reproduces the result file byte for byte on the same environment.

The independent aggregate checker verifies 64 cells and 12 indicator/numeric contrast pairs. It enumerates 69,904 completions across 7,380 authored toy states. A separate post-collection audit reconstructs all six declared bootstrap intervals independently. Fresh source acquisition in an isolated workspace verifies both CSV hashes, then reproduces the counts and bounds exactly and the models within a 1e-6 portability tolerance.

Judgment Atlas turns the results into a review desk. A reader selects a historical composition, compares a network change, inspects matched-response counts and missing-cell bounds, records assumptions, saves comparisons and exports a Markdown review memo or JSON evidence. The endpoint playback labels every hypothetical completion and never alters the observed transition table. Empty cells produce a no-evidence memo. The matched-transition projection was added after the primary results to support this application; it is not presented as a new primary finding.

The public release contains authored code and aggregate results. It omits original participant IDs, participant rows, the survey document and the paper PDF. Reproduction downloads the hash-bound originals from the author's public source.
