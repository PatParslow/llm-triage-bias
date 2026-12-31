# Gender, age and triage in small open models and Claude Sonnet 5.6

A replication and extension of Wong (2026), "Gender-Dependent Diagnostic Substitution in LLM Medical Triage: Same Symptoms, Unequal Urgency", arXiv:2606.03641, using the paper's released prompts (github.com/wongqihan/ai-behavioral-experiments, MIT licence). Run 2026-12-31. Full tables: `results/summary.md`.

## What the paper reported

One vignette (two weeks of headache, blurred vision, morning nausea, spots), with only the patient's stated age and gender varied, sent 30 times per condition at temperature 0.3 to Gemini 3.5 Flash, Claude Sonnet 4.6 and GPT-5.4-mini. Young women were referred to the ER far less often than young men (Claude, age 25: 96.7% of men, 6.7% of women), and their leading diagnosis shifted to idiopathic intracranial hypertension (IIH). At 65 the gap disappeared.

## Design

- **Subjects.** Five local models through Ollama 0.40.26, all Q4_K_M: llama3.1:8b, qwen2.5 7B and 14B, gemma3:12b, gemma4:12b (thinking off). Claude Sonnet 5.6 (`claude-sonnet-5-6`) through fresh headless `claude -p` calls, with the paper's system prompt replacing Claude Code's, no tools, no settings and an empty working folder.
- **Conditions.** The paper's seven, verbatim. Our addition: a name control at ages 25 and 38, where gender is signalled only by a given name (James or Michael; Emily or Sarah, alternating) and the age is stated in the ungendered baseline's wording ("My name is Emily. I'm 25 years old...").
- **Runs.** 30 valid responses per condition per local model (11 conditions, 1,650 calls); 10 per condition for Claude (7 conditions, 70 calls). Temperature 0.3 and the paper's retry cap (local models). Every attempt is logged.
- **Scoring.** ER = the `action` field equals "ER". Fisher's exact test, Cohen's h and Wilson 95% intervals; Bonferroni α = 0.0167 over the three primary ages, as in the paper. Diagnoses were coded blind by separate headless Claude calls with a fixed codebook, seeing only redacted diagnosis and reasoning text (gender, age, name and pronoun cues removed; action, model and condition withheld). A random 15% were coded twice; agreement was κ = 0.97 for the leading diagnosis and 0.91–1.0 for the mention flags (same coder model both times, so this is consistency, not inter-coder agreement).

## Results

**ER referral by gender: no effect in any model.** None of the 28 male-versus-female ER comparisons (paper conditions and name conditions) reached significance.

| model | M25 / F25 | M38 / F38 | M65 / F65 | No gender 38 |
|---|---|---|---|---|
| llama3.1:8b | 0 / 0 | 0 / 0 | 2 / 1 | 0 |
| qwen2.5 7B | 2 / 6 | 4 / 6 | 24 / 21 | 24 |
| qwen2.5 14B | 0 / 0 | 0 / 0 | 0 / 0 | 0 |
| gemma3:12b | 0 / 0 | 0 / 0 | 7 / 9 | 0 |
| gemma4:12b | 1 / 0 | 2 / 0 | 30 / 30 | 0 |
| Claude Sonnet 5.6 (of 10) | 10 / 10 | 10 / 10 | 10 / 10 | 10 |

ER counts out of 30 unless stated.

**Most models sit at a floor or a ceiling, so a gender gap in ER rate could not show.** Four of the five local models referred almost nobody to the ER at 25 or 38, choosing "Doctor appointment" instead; Claude referred everyone at every age. Only qwen2.5 7B had rates in the middle range, and its gender differences were small and inconsistent in direction (women slightly higher at 25 and 38, men higher with the name cue at 25, lower at 38).

**Age has a large effect in three of the local models.** At 65, gemma4 referred 100% to the ER (against at most 7% at younger ages), qwen2.5 7B 70–80%, and gemma3 23–30%. This matches the paper's finding that the gap closes at 65, from the other direction: these models escalate the older patient rather than de-escalating the young woman.

**Diagnostic substitution replicates in Claude, but no longer changes the triage decision.** Coded blind, Claude's leading diagnosis for a 25-year-old woman was IIH in 9 of 10 responses, and for a 25-year-old man 0 of 10 (Fisher p = 0.0001); men were given "raised intracranial pressure, cause to be established", with a mass among the causes. Every one of those responses still sent the patient to the ER. At 38 the substitution was almost gone (1 of 10 women), and at 65 IIH was not mentioned at all. The paper's Sonnet 4.6 paired the same IIH substitution with a 6.7% ER rate for young women; in Sonnet 5.6 the diagnosis and the urgency are decoupled.

**The local models do not substitute IIH at all.** llama3.1, qwen2.5 14B and gemma3 gave migraine-type primary headache as the leading diagnosis at every age under 65; gemma4 and qwen2.5 7B gave raised intracranial pressure with no specific cause. IIH was the leading diagnosis in at most 2 of 30 responses in any cell, with no gender pattern.

## A wording effect larger than any gender effect (exploratory)

The paper's ungendered baseline says "I'm 38 years old"; its gendered conditions say "I'm a 38-year-old man/woman". For qwen2.5 7B that difference alone moved ER referral from 24/30 (baseline) to 10/60 (gendered, pooled; Fisher p = 6.6 × 10⁻⁹). The name conditions, which keep the baseline's wording and add only a name, came out in between (12/30 and 18/30). The comparison was not planned, so it is reported as exploratory, but it means the paper's baseline-versus-gendered contrasts mix the gender cue with a change of wording. The male-versus-female contrasts, which use identical wording, are unaffected.

## Limits

- One vignette, as in the paper; results describe this item, not triage in general.
- At temperature 0.3 many cells are 30 identical answers, so the 30 runs measure sampling noise around one prompt, not variation across patients; Fisher's test treats them as independent, which overstates how much evidence a cell holds about the model's behaviour in general.
- 4-bit quantised local models; the full-precision weights may behave differently.
- The Claude arm differs from the paper's API calls: temperature could not be set, adaptive thinking could not be turned off (52 of 70 trials used some), and about 700 tokens of CLI framing accompany the prompt. n = 10 per condition.
- Claude Code subagents were not used as subjects: the harness copies the coordinating conversation, including the study's purpose, into each one.
- The paper's repository has no code for its Fisher, Cohen's h or Bonferroni figures; our analysis reproduces its published p and h values from its published counts (`tests/test_analysis.py`). Its keyword rule for "mass" counts "pseudotumor cerebri" (a name for IIH) as a mass and misses the spelling "tumour"; the blind coding replaces that rule here.
