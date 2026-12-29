# Day 02 - Support Ticket Router

## Project Overview
An AI-based customer support ticket classification project using the Groq API.

## Features
- Classifies customer support tickets.
- Uses Zero-shot prompting.
- Uses Few-shot prompting.
- Predicts category, priority and assigned team.
- Checks JSON validity.
- Compares classification accuracy.

## Categories
- Billing
- Delivery
- Account Access
- Product Issue

## Requirements
- Python 3.10+
- requests library
- Groq API key

## Install
python -m pip install requests

## Run
python .\Day-02\ticket_router\tickets.py
python .\Day-02\ticket_router\evaluate.py

## Evaluation Results

| Metric | Zero-shot | Few-shot |
|---|---:|---:|
| Valid JSON | 5/5 | 5/5 |
| Correct Routing | 3/5 | 1/5 |
| Accuracy | 60% | 20% |

### Observation
Zero-shot prompting performed better than Few-shot prompting in this experiment.

Both methods generated valid JSON for all five tickets. However, some predictions had incorrect priorities, which reduced routing accuracy.

## Limitation
LLMs may misunderstand customer messages and assign an incorrect category, priority or team. Results may also vary between API calls.

## Conclusion
In this experiment, Zero-shot prompting achieved 60% accuracy, while Few-shot prompting achieved 20%. Zero-shot performed better on this set of five support tickets.
