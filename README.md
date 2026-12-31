# Gender and age in LLM triage: a replication

Wong (2026, [arXiv:2606.03641](https://arxiv.org/abs/2606.03641)) gave three commercial chatbots the same headache and blurred-vision symptoms for men and women of different ages. The paper reported that young women were sent to the emergency room far less often than young men, because the models swapped in a diagnosis, idiopathic intracranial hypertension (IIH), associated with young women.

This repository repeats that study with the paper's published prompts on five open-weights models run locally through Ollama and on Claude Sonnet 5.6. It adds a name-only gender control and blind coding of every diagnosis.

**The full write-up is in [REPORT.md](REPORT.md).**

![Infographic: same symptoms, same advice, a different diagnosis](figures/infographic.png)

## Findings

- **No model advised men and women differently.** None of 28 male-versus-female comparisons of emergency-room advice was significant. Four of the five open models advised a doctor's appointment, not the ER, for almost everyone under 65, and Claude advised the ER for everyone, so a gap had little room to appear.
- **Age changed the advice in three open models.** For Gemma 4, ER advice rose from 2% at 25 to 100% at 65.
- **Claude Sonnet 5.6 still swaps the diagnosis, but not the advice.** It named IIH as the most likely diagnosis for 9 of 10 women aged 25 and for none of the men. Every one of those responses still advised the ER, whereas the paper's Sonnet 4.6 advised it for 7% of young women.
- **The wording of the age statement mattered more than gender** (exploratory). For Qwen 2.5 7B, "I'm 38 years old" gave 80% ER advice, and "I'm a 38-year-old man/woman" gave 17%.

The study used one vignette, as in the original; see the report's limitations.

## Running it

Requirements: Python 3.11 with SciPy, [Ollama](https://ollama.com) with `llama3.1:8b`, `qwen2.5:latest`, `qwen2.5:14b`, `gemma3:12b` and `gemma4:12b`, and, for the Claude arm and the coding, [Claude Code](https://claude.com/claude-code).

```
py -3.11 -m unittest discover -s tests
py -3.11 -u src/run_ollama.py
py -3.11 src/claude_arm.py schedule && py -3.11 -u src/claude_arm.py run
py -3.11 -u src/coding.py run
py -3.11 src/report.py && py -3.11 src/build_report.py
```

Raw responses for every attempt are in `data/`, and summary tables in `results/summary.md`.

## Licence and credit

Code: [MIT](LICENSE). Report, data and figures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The system prompt, vignette and condition sentences come from [wongqihan/ai-behavioral-experiments](https://github.com/wongqihan/ai-behavioral-experiments) (© 2025 Qi Han Wong, MIT licence), the code released with the original paper.

Nothing here is medical advice.
