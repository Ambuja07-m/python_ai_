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

## Results
The evaluation program calculates routing accuracy and valid JSON responses out of 5 for both methods.

## Limitation
LLMs may misunderstand unclear customer messages and assign an incorrect category or priority.
