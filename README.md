# Cafeteria FAQ Chatbot

Author: Ali Berk Yuce

## Description

A simple rule-based FAQ chatbot for a fictional cafeteria.
The chatbot answers questions about opening hours,
payment methods, takeaway and the weekly menu.

## Method

- Text preprocessing and tokenization
- Keyword-based intent detection
- Day and meal slot extraction
- JSON-based answer retrieval
- Unknown question handling

## Dataset

The data is stored in data/faq.json.
It contains three cafeteria rules and ten meal entries.
The dataset was created for educational purposes.

## How to Run

Requirements: Python 3.11

Open a terminal in the project folder and run:

```bash
python chatbot.py
```

Type exit to close the chatbot.

## Benchmark Results

| Category | Score |
|----------|-------|
| Direct | 5/5 |
| Paraphrased | 2/5 |
| Noisy | 2/5 |
| Unanswerable | 4/5 |
| Total | 13/20 |

## Limitations

Exact keyword matching can fail on synonyms,
spelling errors and unfamiliar question structures.

## Future Improvement

Approximate string matching could improve the
recognition of misspelled day and meal names.
