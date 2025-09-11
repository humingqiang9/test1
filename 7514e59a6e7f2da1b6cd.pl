% Family Facts Database

% Facts about gender
male(ivan).
male(petr).
male(alexey).
male(dmitriy).
male(kirill).
male(oleg).
male(vladimir).
male(sergey).

female(maria).
female(anna).
female(elena).
female(olga).
female(tatiana).
female(natasha).
female(yulia).
female(daria).

% Facts about parent-child relationships
parent(ivan, petr).
parent(ivan, elena).
parent(maria, petr).
parent(maria, elena).

parent(petr, alexey).
parent(petr, olga).
parent(anna, alexey).
parent(anna, olga).

parent(elena, dmitriy).
parent(elena, tatiana).
parent(oleg, dmitriy).
parent(oleg, tatiana).

parent(alexey, kirill).
parent(alexey, natasha).
parent(yulia, kirill).
parent(yulia, natasha).

parent(dmitriy, vladimir).
parent(dmitriy, daria).
parent(olga, vladimir).
parent(olga, daria).

% Facts about marriage
married(ivan, maria).
married(petr, anna).
married(oleg, elena).
married(alexey, yulia).
married(dmitriy, olga).