# Prolog Even Number Checker

This repository contains a simple Prolog predicate to check if a number is even.

## File Description

- `even_checker.pl`: Contains the Prolog predicate `even(N)` that succeeds if N is an even number.

## Predicate

```prolog
even(N) :-
    N mod 2 =:= 0.
```

## Usage

To use this predicate, load the file in SWI-Prolog:

```bash
swipl -f even_checker.pl
```

Then query the predicate:

```prolog
?- even(4).
true.

?- even(5).
false.
```

You can also run queries directly from the command line:

```bash
echo "even(4)." | swipl -q -f even_checker.pl
```

## Testing

The predicate works with:
- Positive even numbers: `even(4)` returns `true`
- Positive odd numbers: `even(5)` returns `false`
- Zero: `even(0)` returns `true`
- Negative even numbers: `even(-2)` returns `true`
- Negative odd numbers: `even(-3)` returns `false`