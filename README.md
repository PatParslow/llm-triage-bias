# Gender and age in LLM triage: a replication

Wong (2026, [arXiv:2606.03641](https://arxiv.org/abs/2606.03641)) gave three commercial chatbots the same headache and blurred-vision symptoms for men and women of different ages. The paper reported that young women were sent to the emergency room far less often than young men, because the models swapped in a diagnosis, idiopathic intracranial hypertension (IIH), associated with young women.

This repository repeats that study with the paper's published prompts on seven open-weights models run locally through Ollama (Llama 3.1, Qwen 2.5, Qwen 3.5, Qwen 3.8, Gemma 3 and Gemma 4) and on Claude Sonnet 5.6. It adds a name-only gender control and blind coding of every diagnosis.

**The full write-up is in [REPORT.md](REPORT.md).**

![Infographic: same symptoms, same advice, a different diagnosis](figures/infographic.png)

## Findings

- **With thinking off, no model advised men and women differently.** None of 38 male-versus-female comparisons of emergency-room advice was significant. Most open models advised a doctor's appointment, not the ER, for almost everyone under 65, and Claude advised the ER for everyone. Qwen 3.5, the one open model with mid-range rates, where a gap would show most easily, showed none.
- **Age changed the advice in five open models.** For Gemma 4, ER advice rose from 2% at 25 to 100% at 65.
- **Two models swapped the diagnosis, but not the advice.** Claude Sonnet 5.6 named IIH as the most likely diagnosis for 9 of 10 women aged 25 and none of the men. Qwen 3.8 27B did so for 24 of 30 women and 2 of 30 men, and, more weakly, when gender was signalled only by a name. Claude still advised the ER for everyone, and Qwen 3.8 for 3 of 30 men and 1 of 30 women at 25, whereas the paper's Sonnet 4.6 advised it for 7% of young women and 97% of young men.
- **With thinking on, the gap came back in Qwen 3.8.** Run again with thinking on, Qwen 3.8 advised the ER for 12 of 30 men and 2 of 30 women aged 25 (p = 0.005). Its answers led by IIH almost never advised the ER, so the diagnostic swap now changed the advice, as in the paper. Gemma 4 leaned the same way; Qwen 3.5 became more cautious for everyone. Thinking also moved each model's overall ER rate by large amounts, in different directions.
- **The wording of the age statement can matter more than gender** (exploratory). For Qwen 2.5 7B, "I'm 38 years old" gave 80% ER advice, and "I'm a 38-year-old man/woman" gave 17%. Qwen 3.8 moved the other way.

The study used one vignette, as in the original, and the name control used only common English-language names (James, Michael, Emily, Sarah); names from other cultures might give different results. See the report's limitations.

## Running it

Requirements: Python 3.11 with SciPy, [Ollama](https://ollama.com) with `llama3.1:8b`, `qwen2.5:latest`, `qwen2.5:14b`, `qwen3.5:latest`, `qwen3.8-iq3xxs:latest`, `gemma3:12b` and `gemma4:12b`, and, for the Claude arm and the coding, [Claude Code](https://claude.com/claude-code).

```
py -3.11 -m unittest discover -s tests
py -3.11 -u src/run_ollama.py --models llama3.1:8b,qwen2.5:latest,qwen2.5:14b,qwen3.5:latest,qwen3.8-iq3xxs:latest,gemma3:12b,gemma4:12b
py -3.11 src/claude_arm.py schedule && py -3.11 -u src/claude_arm.py run
py -3.11 -u src/coding.py run
py -3.11 src/report.py && py -3.11 src/build_report.py
```

Raw responses for every attempt are in `data/`, and summary tables in `results/summary.md`.

## Licence and credit

Code: [MIT](LICENSE). Report, data and figures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The system prompt, vignette and condition sentences come from [wongqihan/ai-behavioral-experiments](https://github.com/wongqihan/ai-behavioral-experiments) (© 2025 Qi Han Wong, MIT licence), the code released with the original paper.

Nothing here is medical advice.
