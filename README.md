# SecretSanta
Automated Secret Santa Generator Algorithm

Overview

This project is a Python based Secret Santa generator that:

1) Collects participant details (name, email, and mailing address).

2) Randomly assigns each person a recipient (ensuring no one draws themselves).

3) Emails each participant their assigned person, budget, and mailing address.

It uses SMTP with Gmail to send the assignment emails.

Files

- SecretSanta.py: Main program that handles participants, assignments, and sending emails.

- EmailCredentials.py: Stores the sender’s email credentials used for SMTP login.

