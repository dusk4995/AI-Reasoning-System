% AI Legal Reasoning System

% Loan Eligibility Rules

% A person is eligible for a loan if:
% - They have income
% - They have a good credit score
% - They have no previous defaults

loan_eligible(X) :-
    income(X),
    good_credit(X),
    no_default(X).

% Bail Eligibility Rules

% A person is eligible for bail if:
% - They do NOT have a criminal record

bail_eligible(X) :-
    \+ criminal_record(X).

% Dynamic Declarations (IMPORTANT)

% These tell Prolog that facts can be added/removed at runtime

:- dynamic income/1.
:- dynamic good_credit/1.
:- dynamic no_default/1.
:- dynamic criminal_record/1.