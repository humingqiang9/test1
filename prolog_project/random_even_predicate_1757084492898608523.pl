% Predicate to check if a number is even
% even_number(+N) succeeds if N is an even number

even_number(N) :-
    N mod 2 =:= 0.

% Example usage:
% ?- even_number(4).
% true.
%
% ?- even_number(5).
% false.