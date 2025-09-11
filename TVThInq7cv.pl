% Family Facts Database

% Gender facts
male(ivan).
male(petr).
male(alexey).
female(maria).
female(olga).
female(ekaterina).

% Parent-child relationships
parent(ivan, petr).
parent(ivan, olga).
parent(maria, petr).
parent(maria, olga).
parent(petr, alexey).
parent(ekaterina, alexey).

% Family roles
father(ivan, petr).
father(ivan, olga).
mother(maria, petr).
mother(maria, olga).
husband(ivan, maria).
wife(maria, ivan).

% Derived relationships
child(petr, ivan).
child(petr, maria).
child(olga, ivan).
child(olga, maria).
child(alexey, petr).
child(alexey, ekaterina).

% Siblings
sibling(petr, olga).
sibling(olga, petr).