# AccuKnox Technical Assessment - Python & Django

This repository contains the complete execution proofs and source code for the AccuKnox Technical Assessment. 
The project demonstrates core concepts including Django signals synchronization, execution threads, database transactions, and custom Python iterators.

---

## Project Structure

```text
accuknox_assessment/
│
├── accuknox_project/        # Core Django framework configuration folder
│   ├── __init__.py
│   ├── settings.py          # Configuration settings (signals_research registered)
│   ├── urls.py              # Main URL router mapping the /api/test-signal/ endpoint
│   └── wsgi.py
│
├── signals_research/        # Django application folder
│   ├── migrations/          # Automatically generated database schema migrations
│   ├── __init__.py
│   ├── apps.py              # Application initialization
│   ├── models.py            # TestModel declaration with signal binding hook
│   ├── signals.py           # Core implementation of synchronous & atomic signal receiver
│   └── views.py             # Atomic transactional view handling endpoint requests
│
├── rectangle_iterator.py    # Standalone script containing Custom Iterator (Question 4)
├── manage.py                # Django executive CLI tool
├── requirements.txt         # Auto-generated python package version logs
└── .gitignore               # System configuration to clean environmental metadata tracking
```

## Core Assessment Solutions & Technical Proofs
Question 1: Django Signals Execution Behavior (Synchronous by Default)
Concept: By default, Django signals are executed synchronously. The execution pipeline of the initiating caller view blocks entirely until all associated signal receivers have finalized execution.

Verification Log Evidence:

[View] Execution STARTED on Thread ID: 13104
[View] Attempting to save TestModel instance inside transaction...
[Signal] Receiver running on Thread ID: 13104
[Signal] Processing heavy synchronous task...
[5-Second Deliberate Sleep Block Execution]
[Signal] Synchronous signal processing complete.
[View] Database object created. Signal has executed synchronously.

Conclusion: The view operations were held in a waiting state for exactly 5.00 seconds until the signal handler completed, confirming synchronous routing execution flow.

## Question 2: Caller vs. Signal Execution Thread Identifiers
Concept: Django signals run within the exact same operating thread as the caller block.

Verification Evidence: By querying threading.get_ident() within both execution boundaries, the identifiers match identically:

Caller View Thread Identifier: 13104

Signal Receiver Thread Identifier: 13104

## Question 3: Signal Execution Database Transaction Scope
Concept: By default, Django signals execute inside the same database transaction context as the caller process block.

Verification Evidence: The view isolates database creation statements inside an explicit with transaction.atomic(): tracking block and deliberately throws a RuntimeError right after the signal completes execution.

Conclusion: Evaluation verifies that the object creation is fully discarded (Does object exist in DB? False -> Status: ROLLED BACK), proving that errors occurring within the view boundaries trigger a unified rollback of both caller operations and signal data side-effects.

## Question 4: Custom Python Object Iterator Class
Concept: Implementation of a custom class initialization tracking vector yielding properties sequentially.

## Code Reference: 

Contained inside rectangle_iterator.py. Iterating over the object outputs:

{'length': 45}
{'width': 15}


## Execution & Operational Instructions

1 Environment Setup & Virtual Activation:
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

2 Database Scheme Setup & Migrations Execution:
python manage.py makemigrations
python manage.py migrate

3 Launch Regional Server Instance:
python manage.py runserver

Navigate to the endpoint route: http://127.0.0.1:8000/api/test-signal/ to witness the live processing log thread output in your command-line workspace.


4 Run Independent Custom Iterator Test:
python rectangle_iterator.py

