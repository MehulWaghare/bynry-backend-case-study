# Backend Case Study – StockFlow (Bynry)

## Overview
This repository contains my solution for the Backend Engineering Intern case study provided by Bynry.
The goal of this case study is to demonstrate backend engineering thinking, problem-solving ability,
and handling of incomplete real-world requirements.

This is not a full production-ready system. The focus is on clarity, correctness, and reasoning.

---

## Tech Stack (Assumed)
- Python
- Django
- Django REST Framework
- PostgreSQL (assumed database)

---

## Repository Structure
bynry-backend-case-study/
│
├── README.md
├── part1_code_review.md
├── part2_database_design.md
└── part3_low_stock_api/
├── views.py
├── urls.py
└── assumptions.md


---

## Case Study Parts
- **Part 1:** Code Review & Debugging
- **Part 2:** Database Design
- **Part 3:** Low Stock Alerts API (Django)

---

## General Assumptions
- SKU uniqueness is global
- Recent sales activity = last 30 days
- Inventory is warehouse-specific
- Each product has one primary supplier

---

## Notes
This solution is intentionally scoped to highlight backend design decisions,
API logic, and reasoning under ambiguous requirements.
