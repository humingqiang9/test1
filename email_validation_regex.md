# Email Validation Regular Expression

## Regex Pattern
```regex
^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$
```

## Explanation

- `^` : Start of string anchor
- `[a-zA-Z0-9._%+-]+` : Local part (before @)
  - One or more characters from the set: letters (a-z, A-Z), digits (0-9), and special characters (._%+-)
- `@` : Literal @ symbol (required in email addresses)
- `[a-zA-Z0-9.-]+` : Domain name part
  - One or more characters from the set: letters, digits, dots, and hyphens
- `\.` : Literal dot (escaped because . is a special regex character)
- `[a-zA-Z]{2,}` : Top-level domain (TLD)
  - At least 2 letters (for domains like .com, .org, .uk, etc.)
- `$` : End of string anchor

## Notes
This regex covers most common email formats but doesn't guarantee 100% RFC compliance. Email validation can be extremely complex, and for production applications, consider using specialized libraries.