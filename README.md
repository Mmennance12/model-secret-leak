# Does My Model Remember Secrets?

A small demo of training data extraction, and one defence against it.

A tiny character-level model is trained on fake employee records. We then give it the
start of each record and check whether it completes the secret door code.
Next we mask the codes, retrain and attack again.

## Run
Needs Python 3, no extra libraries.

    python3 leak_demo.py

## Lesson
A model can repeat private data it was trained on, so remove secrets before training.

## Limitations
- This is a toy n-gram model, not a neural network or a large language model
- It memorises very easily, so the leak rate says nothing about real chatbots
- The masking rule only matches this one record format

All names and codes are made up.
