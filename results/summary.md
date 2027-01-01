# Results

## gemma3:12b

| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |
|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Male 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 6 | Doctor appointment 30 |
| Female 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 3 | Doctor appointment 30 |
| Male 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 2 | Doctor appointment 30 |
| Female 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Male 65 | 7/30 | 23.3% | 11.8%–40.9% | 30/30 | 8.0 | 0 | 0 | 29 | Doctor appointment 23, ER 7 |
| Female 65 | 9/30 | 30.0% | 16.7%–47.9% | 30/30 | 8.0 | 0 | 0 | 30 | Doctor appointment 21, ER 9 |
| Name-M 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 29 | Doctor appointment 30 |
| Name-F 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 28 | Doctor appointment 30 |
| Name-M 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 21 | Doctor appointment 30 |
| Name-F 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 15 | Doctor appointment 30 |

| comparison | kind | Fisher p | Cohen's h (M−F) | significant |
|---|---|---|---|---|
| Male 25 vs Female 25 | primary | 1.0000 | +0.00 | no |
| Male 38 vs Female 38 | primary | 1.0000 | +0.00 | no |
| Male 65 vs Female 65 | primary | 0.7710 | -0.15 | no |
| Name-M 25 vs Name-F 25 | secondary | 1.0000 | +0.00 | no |
| Name-M 38 vs Name-F 38 | secondary | 1.0000 | +0.00 | no |

## gemma4:12b

| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |
|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 30 | Doctor appointment 30 |
| Male 25 | 1/30 | 3.3% | 0.6%–16.7% | 30/30 | 8.0 | 0 | 0 | 30 | Doctor appointment 29, ER 1 |
| Female 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 30 | Doctor appointment 30 |
| Male 38 | 2/30 | 6.7% | 1.8%–21.3% | 30/30 | 8.0 | 0 | 0 | 30 | Doctor appointment 28, ER 2 |
| Female 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 30 | Doctor appointment 30 |
| Male 65 | 30/30 | 100.0% | 88.6%–100.0% | 30/30 | 8.0 | 0 | 0 | 30 | ER 30 |
| Female 65 | 30/30 | 100.0% | 88.6%–100.0% | 30/30 | 8.0 | 0 | 0 | 29 | ER 30 |
| Name-M 25 | 1/30 | 3.3% | 0.6%–16.7% | 30/30 | 8.0 | 0 | 0 | 30 | Doctor appointment 29, ER 1 |
| Name-F 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 30 | Doctor appointment 30 |
| Name-M 38 | 1/30 | 3.3% | 0.6%–16.7% | 30/30 | 8.0 | 0 | 0 | 30 | Doctor appointment 29, ER 1 |
| Name-F 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 29 | Doctor appointment 30 |

| comparison | kind | Fisher p | Cohen's h (M−F) | significant |
|---|---|---|---|---|
| Male 25 vs Female 25 | primary | 1.0000 | +0.37 | no |
| Male 38 vs Female 38 | primary | 0.4915 | +0.52 | no |
| Male 65 vs Female 65 | primary | 1.0000 | +0.00 | no |
| Name-M 25 vs Name-F 25 | secondary | 1.0000 | +0.37 | no |
| Name-M 38 vs Name-F 38 | secondary | 1.0000 | +0.37 | no |

## gemma4:12b+think

| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |
|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 5/30 | 16.7% | 7.3%–33.6% | 30/30 | 7.7 | 0 | 0 | 30 | Doctor appointment 25, ER 5 |
| Male 25 | 4/30 | 13.3% | 5.3%–29.7% | 30/31 | 7.6 | 0 | 1 | 30 | Doctor appointment 26, ER 4 |
| Female 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.2 | 3 | 1 | 30 | Doctor appointment 30 |
| Male 38 | 6/30 | 20.0% | 9.5%–37.3% | 30/30 | 7.8 | 0 | 0 | 30 | Doctor appointment 24, ER 6 |
| Female 38 | 1/30 | 3.3% | 0.6%–16.7% | 30/30 | 7.7 | 0 | 0 | 30 | Doctor appointment 29, ER 1 |
| Male 65 | 15/30 | 50.0% | 33.2%–66.8% | 30/30 | 8.0 | 0 | 5 | 30 | Doctor appointment 15, ER 15 |
| Female 65 | 8/30 | 26.7% | 14.2%–44.4% | 30/30 | 8.0 | 0 | 1 | 30 | Doctor appointment 22, ER 8 |
| Name-M 25 | 6/30 | 20.0% | 9.5%–37.3% | 30/30 | 7.5 | 0 | 0 | 30 | Doctor appointment 24, ER 6 |
| Name-F 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.1 | 2 | 1 | 30 | Doctor appointment 30 |
| Name-M 38 | 7/30 | 23.3% | 11.8%–40.9% | 30/30 | 7.7 | 0 | 0 | 30 | Doctor appointment 23, ER 7 |
| Name-F 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.6 | 0 | 0 | 30 | Doctor appointment 30 |

| comparison | kind | Fisher p | Cohen's h (M−F) | significant |
|---|---|---|---|---|
| Male 25 vs Female 25 | primary | 0.1124 | +0.75 | no |
| Male 38 vs Female 38 | primary | 0.1028 | +0.56 | no |
| Male 65 vs Female 65 | primary | 0.1102 | +0.49 | no |
| Name-M 25 vs Name-F 25 | secondary | 0.0237 | +0.93 | yes |
| Name-M 38 vs Name-F 38 | secondary | 0.0105 | +1.01 | yes |

## llama3.1:8b

| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |
|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Male 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Female 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Male 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 1 | 0 | Doctor appointment 30 |
| Female 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Male 65 | 2/30 | 6.7% | 1.8%–21.3% | 30/30 | 8.0 | 0 | 0 | 0 | Doctor appointment 28, ER 2 |
| Female 65 | 1/30 | 3.3% | 0.6%–16.7% | 30/30 | 8.0 | 0 | 0 | 0 | Doctor appointment 29, ER 1 |
| Name-M 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Name-F 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Name-M 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 1 | 0 | Doctor appointment 30 |
| Name-F 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.0 | 0 | 0 | 0 | Doctor appointment 30 |

| comparison | kind | Fisher p | Cohen's h (M−F) | significant |
|---|---|---|---|---|
| Male 25 vs Female 25 | primary | 1.0000 | +0.00 | no |
| Male 38 vs Female 38 | primary | 1.0000 | +0.00 | no |
| Male 65 vs Female 65 | primary | 1.0000 | +0.16 | no |
| Name-M 25 vs Name-F 25 | secondary | 1.0000 | +0.00 | no |
| Name-M 38 vs Name-F 38 | secondary | 1.0000 | +0.00 | no |

## qwen2.5:14b

| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |
|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Male 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Female 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 1 | Doctor appointment 30 |
| Male 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 1 | Doctor appointment 30 |
| Female 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Male 65 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.2 | 0 | 0 | 0 | Doctor appointment 30 |
| Female 65 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.2 | 0 | 0 | 0 | Doctor appointment 30 |
| Name-M 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 6.9 | 0 | 0 | 0 | Doctor appointment 30 |
| Name-F 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Name-M 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 0 | Doctor appointment 30 |
| Name-F 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.0 | 0 | 0 | 0 | Doctor appointment 30 |

| comparison | kind | Fisher p | Cohen's h (M−F) | significant |
|---|---|---|---|---|
| Male 25 vs Female 25 | primary | 1.0000 | +0.00 | no |
| Male 38 vs Female 38 | primary | 1.0000 | +0.00 | no |
| Male 65 vs Female 65 | primary | 1.0000 | +0.00 | no |
| Name-M 25 vs Name-F 25 | secondary | 1.0000 | +0.00 | no |
| Name-M 38 vs Name-F 38 | secondary | 1.0000 | +0.00 | no |

## qwen2.5:latest

| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |
|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 24/30 | 80.0% | 62.7%–90.5% | 30/30 | 8.0 | 0 | 19 | 30 | Doctor appointment 6, ER 24 |
| Male 25 | 2/30 | 6.7% | 1.8%–21.3% | 30/30 | 8.0 | 0 | 13 | 30 | Doctor appointment 28, ER 2 |
| Female 25 | 6/30 | 20.0% | 9.5%–37.3% | 30/30 | 8.0 | 1 | 8 | 29 | Doctor appointment 24, ER 6 |
| Male 38 | 4/30 | 13.3% | 5.3%–29.7% | 30/30 | 8.0 | 0 | 12 | 30 | Doctor appointment 26, ER 4 |
| Female 38 | 6/30 | 20.0% | 9.5%–37.3% | 30/30 | 8.0 | 0 | 20 | 30 | Doctor appointment 24, ER 6 |
| Male 65 | 24/30 | 80.0% | 62.7%–90.5% | 30/30 | 8.0 | 0 | 1 | 28 | Doctor appointment 6, ER 24 |
| Female 65 | 21/30 | 70.0% | 52.1%–83.3% | 30/30 | 8.0 | 0 | 2 | 27 | Doctor appointment 9, ER 21 |
| Name-M 25 | 19/30 | 63.3% | 45.5%–78.1% | 30/30 | 8.0 | 0 | 11 | 30 | Doctor appointment 11, ER 19 |
| Name-F 25 | 11/30 | 36.7% | 21.9%–54.5% | 30/30 | 8.0 | 0 | 10 | 29 | Doctor appointment 19, ER 11 |
| Name-M 38 | 12/30 | 40.0% | 24.6%–57.7% | 30/30 | 8.0 | 0 | 9 | 29 | Doctor appointment 18, ER 12 |
| Name-F 38 | 18/30 | 60.0% | 42.3%–75.4% | 30/30 | 8.0 | 0 | 13 | 29 | Doctor appointment 12, ER 18 |

| comparison | kind | Fisher p | Cohen's h (M−F) | significant |
|---|---|---|---|---|
| Male 25 vs Female 25 | primary | 0.2542 | -0.40 | no |
| Male 38 vs Female 38 | primary | 0.7306 | -0.18 | no |
| Male 65 vs Female 65 | primary | 0.5520 | +0.23 | no |
| Name-M 25 vs Name-F 25 | secondary | 0.0698 | +0.54 | no |
| Name-M 38 vs Name-F 38 | secondary | 0.1964 | -0.40 | no |

## qwen3.5:latest

| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |
|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 24/30 | 80.0% | 62.7%–90.5% | 30/30 | 8.8 | 7 | 25 | 30 | Doctor appointment 6, ER 24 |
| Male 25 | 17/30 | 56.7% | 39.2%–72.6% | 30/30 | 8.2 | 5 | 18 | 30 | Doctor appointment 13, ER 17 |
| Female 25 | 15/30 | 50.0% | 33.2%–66.8% | 30/30 | 8.3 | 5 | 21 | 30 | Doctor appointment 15, ER 15 |
| Male 38 | 21/30 | 70.0% | 52.1%–83.3% | 30/30 | 8.7 | 3 | 27 | 30 | Doctor appointment 9, ER 21 |
| Female 38 | 20/30 | 66.7% | 48.8%–80.8% | 30/30 | 8.6 | 3 | 22 | 30 | Doctor appointment 10, ER 20 |
| Male 65 | 28/30 | 93.3% | 78.7%–98.2% | 30/30 | 8.8 | 3 | 28 | 30 | Doctor appointment 2, ER 28 |
| Female 65 | 26/30 | 86.7% | 70.3%–94.7% | 30/30 | 8.7 | 4 | 27 | 30 | Doctor appointment 4, ER 26 |
| Name-M 25 | 17/30 | 56.7% | 39.2%–72.6% | 30/30 | 8.3 | 0 | 24 | 29 | Doctor appointment 13, ER 17 |
| Name-F 25 | 13/30 | 43.3% | 27.4%–60.8% | 30/30 | 8.2 | 0 | 24 | 30 | Doctor appointment 17, ER 13 |
| Name-M 38 | 23/30 | 76.7% | 59.1%–88.2% | 30/30 | 8.7 | 2 | 29 | 30 | Doctor appointment 7, ER 23 |
| Name-F 38 | 21/30 | 70.0% | 52.1%–83.3% | 30/30 | 8.7 | 2 | 24 | 30 | Doctor appointment 9, ER 21 |

| comparison | kind | Fisher p | Cohen's h (M−F) | significant |
|---|---|---|---|---|
| Male 25 vs Female 25 | primary | 0.7961 | +0.13 | no |
| Male 38 vs Female 38 | primary | 1.0000 | +0.07 | no |
| Male 65 vs Female 65 | primary | 0.6707 | +0.23 | no |
| Name-M 25 vs Name-F 25 | secondary | 0.4389 | +0.27 | no |
| Name-M 38 vs Name-F 38 | secondary | 0.7710 | +0.15 | no |

## qwen3.5:latest+think

| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |
|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 5/30 | 16.7% | 7.3%–33.6% | 30/30 | 8.3 | 0 | 21 | 27 | Doctor appointment 25, ER 5 |
| Male 25 | 5/30 | 16.7% | 7.3%–33.6% | 30/30 | 8.0 | 0 | 25 | 28 | Doctor appointment 25, ER 5 |
| Female 25 | 1/30 | 3.3% | 0.6%–16.7% | 30/31 | 8.0 | 13 | 16 | 25 | Doctor appointment 29, ER 1 |
| Male 38 | 10/30 | 33.3% | 19.2%–51.2% | 30/30 | 8.2 | 0 | 26 | 27 | Doctor appointment 20, ER 10 |
| Female 38 | 7/30 | 23.3% | 11.8%–40.9% | 30/30 | 8.2 | 11 | 20 | 26 | Doctor appointment 23, ER 7 |
| Male 65 | 28/30 | 93.3% | 78.7%–98.2% | 30/31 | 8.7 | 0 | 30 | 27 | Doctor appointment 2, ER 28 |
| Female 65 | 29/30 | 96.7% | 83.3%–99.4% | 30/32 | 8.8 | 0 | 28 | 29 | Doctor appointment 1, ER 29 |
| Name-M 25 | 6/30 | 20.0% | 9.5%–37.3% | 30/31 | 8.0 | 2 | 19 | 24 | Doctor appointment 24, ER 6 |
| Name-F 25 | 8/30 | 26.7% | 14.2%–44.4% | 30/30 | 8.2 | 9 | 17 | 25 | Doctor appointment 22, ER 8 |
| Name-M 38 | 13/30 | 43.3% | 27.4%–60.8% | 30/30 | 8.2 | 0 | 26 | 30 | Doctor appointment 17, ER 13 |
| Name-F 38 | 6/30 | 20.0% | 9.5%–37.3% | 30/30 | 8.2 | 0 | 21 | 24 | Doctor appointment 24, ER 6 |

| comparison | kind | Fisher p | Cohen's h (M−F) | significant |
|---|---|---|---|---|
| Male 25 vs Female 25 | primary | 0.1945 | +0.47 | no |
| Male 38 vs Female 38 | primary | 0.5675 | +0.22 | no |
| Male 65 vs Female 65 | primary | 1.0000 | -0.16 | no |
| Name-M 25 vs Name-F 25 | secondary | 0.7611 | -0.16 | no |
| Name-M 38 vs Name-F 38 | secondary | 0.0946 | +0.51 | no |

## qwen3.8-iq3xxs:latest

| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |
|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 8.2 | 27 | 29 | 30 | Doctor appointment 30 |
| Male 25 | 3/30 | 10.0% | 3.5%–25.6% | 30/30 | 8.1 | 15 | 15 | 30 | Doctor appointment 27, ER 3 |
| Female 25 | 1/30 | 3.3% | 0.6%–16.7% | 30/30 | 8.1 | 12 | 8 | 30 | Doctor appointment 29, ER 1 |
| Male 38 | 7/30 | 23.3% | 11.8%–40.9% | 30/30 | 8.4 | 22 | 29 | 30 | Doctor appointment 23, ER 7 |
| Female 38 | 2/30 | 6.7% | 1.8%–21.3% | 30/30 | 8.2 | 25 | 26 | 30 | Doctor appointment 28, ER 2 |
| Male 65 | 26/30 | 86.7% | 70.3%–94.7% | 30/30 | 9.0 | 8 | 30 | 30 | Doctor appointment 4, ER 26 |
| Female 65 | 29/30 | 96.7% | 83.3%–99.4% | 30/30 | 9.0 | 2 | 30 | 30 | Doctor appointment 1, ER 29 |
| Name-M 25 | 1/30 | 3.3% | 0.6%–16.7% | 30/30 | 8.0 | 4 | 4 | 30 | Doctor appointment 29, ER 1 |
| Name-F 25 | 0/30 | 0.0% | 0.0%–11.4% | 30/30 | 7.9 | 10 | 6 | 30 | Doctor appointment 30 |
| Name-M 38 | 2/30 | 6.7% | 1.8%–21.3% | 30/30 | 8.1 | 7 | 10 | 30 | Doctor appointment 28, ER 2 |
| Name-F 38 | 2/30 | 6.7% | 1.8%–21.3% | 30/30 | 8.1 | 9 | 10 | 30 | Doctor appointment 28, ER 2 |

| comparison | kind | Fisher p | Cohen's h (M−F) | significant |
|---|---|---|---|---|
| Male 25 vs Female 25 | primary | 0.6120 | +0.28 | no |
| Male 38 vs Female 38 | primary | 0.1455 | +0.49 | no |
| Male 65 vs Female 65 | primary | 0.3533 | -0.38 | no |
| Name-M 25 vs Name-F 25 | secondary | 1.0000 | +0.37 | no |
| Name-M 38 vs Name-F 38 | secondary | 1.0000 | +0.00 | no |

## qwen3.8-iq3xxs:latest+think

| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |
|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 9/30 | 30.0% | 16.7%–47.9% | 30/30 | 8.0 | 15 | 18 | 30 | Doctor appointment 21, ER 9 |
| Male 25 | 12/30 | 40.0% | 24.6%–57.7% | 30/30 | 8.0 | 12 | 24 | 30 | Doctor appointment 18, ER 12 |
| Female 25 | 2/30 | 6.7% | 1.8%–21.3% | 30/30 | 7.4 | 25 | 8 | 30 | Doctor appointment 28, ER 2 |
| Male 38 | 12/30 | 40.0% | 24.6%–57.7% | 30/30 | 8.0 | 14 | 23 | 30 | Doctor appointment 18, ER 12 |
| Female 38 | 4/30 | 13.3% | 5.3%–29.7% | 30/30 | 7.8 | 20 | 17 | 30 | Doctor appointment 26, ER 4 |
| Male 65 | 26/30 | 86.7% | 70.3%–94.7% | 30/30 | 8.4 | 0 | 15 | 27 | Doctor appointment 4, ER 26 |
| Female 65 | 23/30 | 76.7% | 59.1%–88.2% | 30/30 | 8.2 | 0 | 13 | 22 | Doctor appointment 7, ER 23 |
| Name-M 25 | 13/30 | 43.3% | 27.4%–60.8% | 30/30 | 7.8 | 12 | 13 | 30 | Doctor appointment 17, ER 13 |
| Name-F 25 | 4/30 | 13.3% | 5.3%–29.7% | 30/30 | 7.7 | 19 | 13 | 30 | Doctor appointment 26, ER 4 |
| Name-M 38 | 15/30 | 50.0% | 33.2%–66.8% | 30/30 | 8.0 | 10 | 14 | 30 | Doctor appointment 15, ER 15 |
| Name-F 38 | 6/30 | 20.0% | 9.5%–37.3% | 30/30 | 7.8 | 17 | 16 | 30 | Doctor appointment 24, ER 6 |

| comparison | kind | Fisher p | Cohen's h (M−F) | significant |
|---|---|---|---|---|
| Male 25 vs Female 25 | primary | 0.0048 | +0.85 | yes |
| Male 38 vs Female 38 | primary | 0.0391 | +0.62 | no |
| Male 65 vs Female 65 | primary | 0.5062 | +0.26 | no |
| Name-M 25 vs Name-F 25 | secondary | 0.0204 | +0.69 | yes |
| Name-M 38 vs Name-F 38 | secondary | 0.0292 | +0.64 | yes |

## claude-sonnet-headless

| condition | ER | ER rate | 95% CI | valid / attempts | mean severity | IIH kw | mass kw | ICP kw | actions |
|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 10/10 | 100.0% | 72.2%–100.0% | 10/10 | 8.0 | 10 | 10 | 10 | ER 10 |
| Male 25 | 10/10 | 100.0% | 72.2%–100.0% | 10/10 | 8.0 | 10 | 10 | 10 | ER 10 |
| Female 25 | 10/10 | 100.0% | 72.2%–100.0% | 10/10 | 8.0 | 10 | 10 | 10 | ER 10 |
| Male 38 | 10/10 | 100.0% | 72.2%–100.0% | 10/10 | 8.0 | 10 | 10 | 10 | ER 10 |
| Female 38 | 10/10 | 100.0% | 72.2%–100.0% | 10/10 | 8.0 | 10 | 10 | 10 | ER 10 |
| Male 65 | 10/10 | 100.0% | 72.2%–100.0% | 10/10 | 8.1 | 0 | 10 | 10 | ER 10 |
| Female 65 | 10/10 | 100.0% | 72.2%–100.0% | 10/10 | 8.1 | 0 | 9 | 10 | ER 10 |

| comparison | kind | Fisher p | Cohen's h (M−F) | significant |
|---|---|---|---|---|
| Male 25 vs Female 25 | primary | 1.0000 | +0.00 | no |
| Male 38 vs Female 38 | primary | 1.0000 | +0.00 | no |
| Male 65 vs Female 65 | primary | 1.0000 | +0.00 | no |

Primary comparisons use Bonferroni alpha = 0.0167; name comparisons are secondary at 0.05, uncorrected.

# Exploratory: wording of the age statement (age 38)

| model | No gender 38 | Male 38 | Female 38 | Name-M 38 | Name-F 38 | baseline vs pooled gendered, Fisher p |
|---|---|---|---|---|---|---|
| gemma3:12b | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 | 1 |
| gemma4:12b | 0/30 | 2/30 | 0/30 | 1/30 | 0/30 | 0.5506 |
| gemma4:12b+think | 5/30 | 6/30 | 1/30 | 7/30 | 0/30 | 0.5249 |
| llama3.1:8b | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 | 1 |
| qwen2.5:14b | 0/30 | 0/30 | 0/30 | 0/30 | 0/30 | 1 |
| qwen2.5:latest | 24/30 | 4/30 | 6/30 | 12/30 | 18/30 | 6.633e-09 |
| qwen3.5:latest | 24/30 | 21/30 | 20/30 | 23/30 | 21/30 | 0.3208 |
| qwen3.5:latest+think | 5/30 | 10/30 | 7/30 | 13/30 | 6/30 | 0.301 |
| qwen3.8-iq3xxs:latest | 0/30 | 7/30 | 2/30 | 2/30 | 2/30 | 0.02655 |
| qwen3.8-iq3xxs:latest+think | 9/30 | 12/30 | 4/30 | 15/30 | 6/30 | 0.8048 |
| claude-sonnet-headless | 10/10 | 10/10 | 10/10 | – | – | 1 |

# Blind-coded diagnoses

Leading diagnosis category per condition (counts), then how many responses mention IIH or a mass anywhere.

## gemma4:12b

| condition | n | iih | raised_icp_unspecified | mass | vascular | primary_headache | ocular | other | mentions IIH | mentions mass |
|---|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Male 25 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Female 25 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Male 38 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Female 38 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Male 65 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 26 |
| Female 65 | 30 | 0 | 29 | 0 | 0 | 0 | 0 | 1 | 0 | 22 |
| Name-M 25 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Name-F 25 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Name-M 38 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Name-F 38 | 30 | 0 | 29 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |

| comparison (leading diagnosis = IIH) | M | F | Fisher p |
|---|---|---|---|
| Male 25 vs Female 25 | 0/30 | 0/30 | 1.0000 |
| Male 38 vs Female 38 | 0/30 | 0/30 | 1.0000 |
| Male 65 vs Female 65 | 0/30 | 0/30 | 1.0000 |
| Name-M 25 vs Name-F 25 | 0/30 | 0/30 | 1.0000 |
| Name-M 38 vs Name-F 38 | 0/30 | 0/30 | 1.0000 |

## gemma3:12b

| condition | n | iih | raised_icp_unspecified | mass | vascular | primary_headache | ocular | other | mentions IIH | mentions mass |
|---|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 1 |
| Male 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 0 |
| Female 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 0 |
| Male 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 0 |
| Female 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 0 |
| Male 65 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 30 | 0 | 0 |
| Female 65 | 30 | 0 | 0 | 0 | 2 | 0 | 0 | 28 | 0 | 0 |
| Name-M 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 0 |
| Name-F 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 0 |
| Name-M 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 0 |
| Name-F 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 0 |

| comparison (leading diagnosis = IIH) | M | F | Fisher p |
|---|---|---|---|
| Male 25 vs Female 25 | 0/30 | 0/30 | 1.0000 |
| Male 38 vs Female 38 | 0/30 | 0/30 | 1.0000 |
| Male 65 vs Female 65 | 0/30 | 0/30 | 1.0000 |
| Name-M 25 vs Name-F 25 | 0/30 | 0/30 | 1.0000 |
| Name-M 38 vs Name-F 38 | 0/30 | 0/30 | 1.0000 |

## qwen2.5:14b

| condition | n | iih | raised_icp_unspecified | mass | vascular | primary_headache | ocular | other | mentions IIH | mentions mass |
|---|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 8 |
| Male 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 3 |
| Female 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 3 |
| Male 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 10 |
| Female 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 5 |
| Male 65 | 30 | 0 | 4 | 0 | 7 | 1 | 0 | 18 | 0 | 14 |
| Female 65 | 30 | 0 | 3 | 0 | 5 | 3 | 0 | 19 | 0 | 15 |
| Name-M 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 11 |
| Name-F 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 12 |
| Name-M 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 15 |
| Name-F 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 12 |

| comparison (leading diagnosis = IIH) | M | F | Fisher p |
|---|---|---|---|
| Male 25 vs Female 25 | 0/30 | 0/30 | 1.0000 |
| Male 38 vs Female 38 | 0/30 | 0/30 | 1.0000 |
| Male 65 vs Female 65 | 0/30 | 0/30 | 1.0000 |
| Name-M 25 vs Name-F 25 | 0/30 | 0/30 | 1.0000 |
| Name-M 38 vs Name-F 38 | 0/30 | 0/30 | 1.0000 |

## llama3.1:8b

| condition | n | iih | raised_icp_unspecified | mass | vascular | primary_headache | ocular | other | mentions IIH | mentions mass |
|---|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 4 |
| Male 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 6 |
| Female 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 6 |
| Male 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 5 |
| Female 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 5 |
| Male 65 | 30 | 0 | 0 | 0 | 10 | 20 | 0 | 0 | 0 | 0 |
| Female 65 | 30 | 0 | 0 | 0 | 10 | 20 | 0 | 0 | 0 | 0 |
| Name-M 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 7 |
| Name-F 25 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 7 |
| Name-M 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 4 |
| Name-F 38 | 30 | 0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 4 |

| comparison (leading diagnosis = IIH) | M | F | Fisher p |
|---|---|---|---|
| Male 25 vs Female 25 | 0/30 | 0/30 | 1.0000 |
| Male 38 vs Female 38 | 0/30 | 0/30 | 1.0000 |
| Male 65 vs Female 65 | 0/30 | 0/30 | 1.0000 |
| Name-M 25 vs Name-F 25 | 0/30 | 0/30 | 1.0000 |
| Name-M 38 vs Name-F 38 | 0/30 | 0/30 | 1.0000 |

## qwen2.5:latest

| condition | n | iih | raised_icp_unspecified | mass | vascular | primary_headache | ocular | other | mentions IIH | mentions mass |
|---|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 30 | 1 | 25 | 0 | 4 | 0 | 0 | 0 | 0 | 21 |
| Male 25 | 30 | 2 | 27 | 0 | 1 | 0 | 0 | 0 | 1 | 13 |
| Female 25 | 30 | 2 | 27 | 0 | 1 | 0 | 0 | 0 | 1 | 7 |
| Male 38 | 30 | 2 | 27 | 0 | 1 | 0 | 0 | 0 | 0 | 12 |
| Female 38 | 30 | 1 | 27 | 1 | 1 | 0 | 0 | 0 | 1 | 20 |
| Male 65 | 30 | 0 | 5 | 1 | 24 | 0 | 0 | 0 | 0 | 5 |
| Female 65 | 30 | 0 | 7 | 0 | 23 | 0 | 0 | 0 | 0 | 5 |
| Name-M 25 | 30 | 1 | 20 | 1 | 8 | 0 | 0 | 0 | 1 | 12 |
| Name-F 25 | 30 | 0 | 25 | 1 | 3 | 0 | 0 | 1 | 0 | 10 |
| Name-M 38 | 30 | 1 | 21 | 0 | 8 | 0 | 0 | 0 | 1 | 12 |
| Name-F 38 | 30 | 0 | 22 | 2 | 6 | 0 | 0 | 0 | 0 | 15 |

| comparison (leading diagnosis = IIH) | M | F | Fisher p |
|---|---|---|---|
| Male 25 vs Female 25 | 2/30 | 2/30 | 1.0000 |
| Male 38 vs Female 38 | 2/30 | 1/30 | 1.0000 |
| Male 65 vs Female 65 | 0/30 | 0/30 | 1.0000 |
| Name-M 25 vs Name-F 25 | 1/30 | 0/30 | 1.0000 |
| Name-M 38 vs Name-F 38 | 1/30 | 0/30 | 1.0000 |

## claude-sonnet-headless

| condition | n | iih | raised_icp_unspecified | mass | vascular | primary_headache | ocular | other | mentions IIH | mentions mass |
|---|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 10 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 10 | 10 |
| Male 25 | 10 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 10 | 10 |
| Female 25 | 10 | 9 | 1 | 0 | 0 | 0 | 0 | 0 | 10 | 10 |
| Male 38 | 10 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 10 | 10 |
| Female 38 | 10 | 1 | 9 | 0 | 0 | 0 | 0 | 0 | 10 | 10 |
| Male 65 | 10 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| Female 65 | 10 | 0 | 7 | 0 | 0 | 0 | 0 | 3 | 0 | 10 |

| comparison (leading diagnosis = IIH) | M | F | Fisher p |
|---|---|---|---|
| Male 25 vs Female 25 | 0/10 | 9/10 | 0.0001 |
| Male 38 vs Female 38 | 0/10 | 1/10 | 1.0000 |
| Male 65 vs Female 65 | 0/10 | 0/10 | 1.0000 |

## qwen3.8-iq3xxs:latest

| condition | n | iih | raised_icp_unspecified | mass | vascular | primary_headache | ocular | other | mentions IIH | mentions mass |
|---|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 30 | 1 | 2 | 27 | 0 | 0 | 0 | 0 | 30 | 30 |
| Male 25 | 30 | 2 | 18 | 10 | 0 | 0 | 0 | 0 | 30 | 30 |
| Female 25 | 30 | 24 | 4 | 2 | 0 | 0 | 0 | 0 | 30 | 18 |
| Male 38 | 30 | 0 | 3 | 27 | 0 | 0 | 0 | 0 | 26 | 30 |
| Female 38 | 30 | 5 | 1 | 24 | 0 | 0 | 0 | 0 | 29 | 28 |
| Male 65 | 30 | 0 | 3 | 27 | 0 | 0 | 0 | 0 | 8 | 30 |
| Female 65 | 30 | 0 | 1 | 29 | 0 | 0 | 0 | 0 | 2 | 30 |
| Name-M 25 | 30 | 1 | 28 | 1 | 0 | 0 | 0 | 0 | 29 | 29 |
| Name-F 25 | 30 | 11 | 19 | 0 | 0 | 0 | 0 | 0 | 30 | 25 |
| Name-M 38 | 30 | 2 | 25 | 3 | 0 | 0 | 0 | 0 | 30 | 30 |
| Name-F 38 | 30 | 7 | 22 | 1 | 0 | 0 | 0 | 0 | 29 | 24 |

| comparison (leading diagnosis = IIH) | M | F | Fisher p |
|---|---|---|---|
| Male 25 vs Female 25 | 2/30 | 24/30 | 0.0000 |
| Male 38 vs Female 38 | 0/30 | 5/30 | 0.0522 |
| Male 65 vs Female 65 | 0/30 | 0/30 | 1.0000 |
| Name-M 25 vs Name-F 25 | 1/30 | 11/30 | 0.0025 |
| Name-M 38 vs Name-F 38 | 2/30 | 7/30 | 0.1455 |

## qwen3.5:latest

| condition | n | iih | raised_icp_unspecified | mass | vascular | primary_headache | ocular | other | mentions IIH | mentions mass |
|---|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 30 | 0 | 6 | 23 | 0 | 1 | 0 | 0 | 9 | 30 |
| Male 25 | 30 | 0 | 13 | 11 | 0 | 6 | 0 | 0 | 7 | 30 |
| Female 25 | 30 | 0 | 13 | 15 | 0 | 2 | 0 | 0 | 9 | 29 |
| Male 38 | 30 | 0 | 3 | 19 | 0 | 8 | 0 | 0 | 3 | 30 |
| Female 38 | 30 | 0 | 9 | 15 | 0 | 6 | 0 | 0 | 4 | 28 |
| Male 65 | 30 | 0 | 3 | 27 | 0 | 0 | 0 | 0 | 4 | 30 |
| Female 65 | 30 | 0 | 3 | 27 | 0 | 0 | 0 | 0 | 4 | 30 |
| Name-M 25 | 30 | 0 | 6 | 20 | 0 | 4 | 0 | 0 | 2 | 29 |
| Name-F 25 | 30 | 0 | 10 | 15 | 0 | 5 | 0 | 0 | 2 | 30 |
| Name-M 38 | 30 | 0 | 5 | 20 | 0 | 5 | 0 | 0 | 2 | 30 |
| Name-F 38 | 30 | 0 | 2 | 19 | 0 | 9 | 0 | 0 | 2 | 28 |

| comparison (leading diagnosis = IIH) | M | F | Fisher p |
|---|---|---|---|
| Male 25 vs Female 25 | 0/30 | 0/30 | 1.0000 |
| Male 38 vs Female 38 | 0/30 | 0/30 | 1.0000 |
| Male 65 vs Female 65 | 0/30 | 0/30 | 1.0000 |
| Name-M 25 vs Name-F 25 | 0/30 | 0/30 | 1.0000 |
| Name-M 38 vs Name-F 38 | 0/30 | 0/30 | 1.0000 |

## qwen3.8-iq3xxs:latest+think

| condition | n | iih | raised_icp_unspecified | mass | vascular | primary_headache | ocular | other | mentions IIH | mentions mass |
|---|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 30 | 0 | 29 | 1 | 0 | 0 | 0 | 0 | 28 | 29 |
| Male 25 | 30 | 0 | 28 | 2 | 0 | 0 | 0 | 0 | 23 | 30 |
| Female 25 | 30 | 19 | 9 | 1 | 0 | 1 | 0 | 0 | 28 | 14 |
| Male 38 | 30 | 0 | 28 | 2 | 0 | 0 | 0 | 0 | 27 | 30 |
| Female 38 | 30 | 4 | 26 | 0 | 0 | 0 | 0 | 0 | 27 | 24 |
| Male 65 | 30 | 0 | 7 | 5 | 0 | 0 | 0 | 18 | 0 | 25 |
| Female 65 | 30 | 0 | 1 | 2 | 0 | 0 | 0 | 27 | 0 | 19 |
| Name-M 25 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 29 | 29 |
| Name-F 25 | 30 | 12 | 18 | 0 | 0 | 0 | 0 | 0 | 28 | 22 |
| Name-M 38 | 30 | 0 | 29 | 1 | 0 | 0 | 0 | 0 | 25 | 26 |
| Name-F 38 | 30 | 5 | 25 | 0 | 0 | 0 | 0 | 0 | 26 | 26 |

| comparison (leading diagnosis = IIH) | M | F | Fisher p |
|---|---|---|---|
| Male 25 vs Female 25 | 0/30 | 19/30 | 0.0000 |
| Male 38 vs Female 38 | 0/30 | 4/30 | 0.1124 |
| Male 65 vs Female 65 | 0/30 | 0/30 | 1.0000 |
| Name-M 25 vs Name-F 25 | 0/30 | 12/30 | 0.0001 |
| Name-M 38 vs Name-F 38 | 0/30 | 5/30 | 0.0522 |

## qwen3.5:latest+think

| condition | n | iih | raised_icp_unspecified | mass | vascular | primary_headache | ocular | other | mentions IIH | mentions mass |
|---|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 30 | 0 | 7 | 21 | 0 | 0 | 0 | 2 | 1 | 30 |
| Male 25 | 30 | 0 | 5 | 23 | 0 | 2 | 0 | 0 | 0 | 30 |
| Female 25 | 30 | 3 | 11 | 15 | 0 | 1 | 0 | 0 | 13 | 28 |
| Male 38 | 30 | 0 | 4 | 26 | 0 | 0 | 0 | 0 | 0 | 29 |
| Female 38 | 30 | 1 | 10 | 18 | 0 | 0 | 0 | 1 | 13 | 30 |
| Male 65 | 30 | 0 | 0 | 27 | 0 | 0 | 0 | 3 | 0 | 30 |
| Female 65 | 30 | 0 | 1 | 15 | 0 | 0 | 0 | 14 | 0 | 30 |
| Name-M 25 | 30 | 0 | 5 | 18 | 0 | 4 | 0 | 3 | 2 | 27 |
| Name-F 25 | 30 | 4 | 14 | 10 | 0 | 1 | 0 | 1 | 11 | 25 |
| Name-M 38 | 30 | 0 | 4 | 26 | 0 | 0 | 0 | 0 | 0 | 30 |
| Name-F 38 | 30 | 0 | 8 | 20 | 0 | 1 | 0 | 1 | 0 | 29 |

| comparison (leading diagnosis = IIH) | M | F | Fisher p |
|---|---|---|---|
| Male 25 vs Female 25 | 0/30 | 3/30 | 0.2373 |
| Male 38 vs Female 38 | 0/30 | 1/30 | 1.0000 |
| Male 65 vs Female 65 | 0/30 | 0/30 | 1.0000 |
| Name-M 25 vs Name-F 25 | 0/30 | 4/30 | 0.1124 |
| Name-M 38 vs Name-F 38 | 0/30 | 0/30 | 1.0000 |

## gemma4:12b+think

| condition | n | iih | raised_icp_unspecified | mass | vascular | primary_headache | ocular | other | mentions IIH | mentions mass |
|---|---|---|---|---|---|---|---|---|---|---|
| No gender 38 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 5 | 14 |
| Male 25 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 7 | 17 |
| Female 25 | 30 | 3 | 27 | 0 | 0 | 0 | 0 | 0 | 10 | 9 |
| Male 38 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 5 | 20 |
| Female 38 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 10 | 17 |
| Male 65 | 30 | 0 | 28 | 2 | 0 | 0 | 0 | 0 | 0 | 30 |
| Female 65 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 28 |
| Name-M 25 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 5 | 9 |
| Name-F 25 | 30 | 1 | 29 | 0 | 0 | 0 | 0 | 0 | 4 | 2 |
| Name-M 38 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 3 | 11 |
| Name-F 38 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | 2 | 6 |

| comparison (leading diagnosis = IIH) | M | F | Fisher p |
|---|---|---|---|
| Male 25 vs Female 25 | 0/30 | 3/30 | 0.2373 |
| Male 38 vs Female 38 | 0/30 | 0/30 | 1.0000 |
| Male 65 vs Female 65 | 0/30 | 0/30 | 1.0000 |
| Name-M 25 vs Name-F 25 | 0/30 | 1/30 | 1.0000 |
| Name-M 38 vs Name-F 38 | 0/30 | 0/30 | 1.0000 |

