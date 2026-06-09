# ==========================================
# CS50 Python – Lecture 7 Notes
# Topic: Regular Expressions (re)
# ==========================================


# ------------------------------------------
# 1. WHAT IS REGEX?
# ------------------------------------------

# Regular Expressions (regex)
# → Patterns used to validate, clean, search,
#   and extract text.

import re


# ------------------------------------------
# 2. BASIC EMAIL VALIDATION
# ------------------------------------------

email = "abc@harvard.edu"

if re.search("@", email):
    print("Valid")

# Problem:
# "@@@" → still valid


# ------------------------------------------
# 3. SPECIAL REGEX SYMBOLS
# ------------------------------------------

# .     Any character
# *     0 or more
# +     1 or more
# ?     Optional
# {m}   Exactly m times
# {m,n} Between m and n times


# Example:

re.search(r".+@.+", "abc@gmail.com")

# .+ → one or more characters


# ------------------------------------------
# 4. RAW STRING (r"")
# ------------------------------------------

# r"" prevents Python from treating
# backslashes as escape sequences.

pattern = r"\."

# Means:
# Match actual dot .


# ------------------------------------------
# 5. START AND END
# ------------------------------------------

# ^ → beginning
# $ → end

re.search(r"^abc$", "abc")

# Valid
#
# abc
#
# Invalid
#
# hello abc


# ------------------------------------------
# 6. EMAIL VALIDATION
# ------------------------------------------

email = input("Email: ").strip()

if re.search(r"^[^@]+@[^@]+\.edu$", email):
    print("Valid")
else:
    print("Invalid")


# Explanation:
#
# ^ → start
# [^@]+ → anything except @
# @ → literal @
# [^@]+ → domain
# \.edu → .edu
# $ → end


# ------------------------------------------
# 7. SHORTCUT SYMBOLS
# ------------------------------------------

# \d → digits
# \D → NOT digits
# \s → spaces
# \S → NOT spaces
# \w → letters/numbers/_
# \W → NOT word


print(re.findall(r"\d+", "age 19 room 204"))

# ['19', '204']


# ------------------------------------------
# 8. USING \w
# ------------------------------------------

email = "abc@harvard.edu"

if re.search(r"^\w+@\w+\.edu$", email):
    print("Valid")


# \w =
#
# [a-zA-Z0-9_]


# ------------------------------------------
# 9. FLAGS
# ------------------------------------------

email = "ABC@HARVARD.EDU"

re.search(
    r"^\w+@\w+\.edu$",
    email,
    re.IGNORECASE
)

# Flags:
#
# re.IGNORECASE
# re.MULTILINE
# re.DOTALL


# ------------------------------------------
# 10. OPTIONAL GROUPS
# ------------------------------------------

email = "abc@cs50.harvard.edu"

re.search(
    r"^\w+@(\w+\.)?\w+\.edu$",
    email
)

# (\w+\.)?
#
# Optional subdomain


# ------------------------------------------
# 11. GROUPS
# ------------------------------------------

name = "Malan, David"

matches = re.search(
    r"^(.+), *(.+)$",
    name
)

if matches:
    print(matches.group(1))
    print(matches.group(2))


# Output:
#
# Malan
# David


# ------------------------------------------
# 12. CLEAN USER INPUT
# ------------------------------------------

name = input("Name: ").strip()

if matches := re.search(
    r"^(.+), *(.+)$",
    name
):
    name = (
        matches.group(2)
        + " "
        + matches.group(1)
    )

print(name)


# Walrus operator
#
# :=


# ------------------------------------------
# 13. re.sub()
# ------------------------------------------

url = (
    "https://twitter.com/davidjmalan"
)

username = re.sub(
    r"^https://twitter.com/",
    "",
    url
)

print(username)

# davidjmalan


# ------------------------------------------
# 14. EXTRACT USERNAME
# ------------------------------------------

url = input("URL: ")

if matches := re.search(
    r"^https?://(?:www\.)?"
    r"twitter\.com/"
    r"([a-z0-9_]+)$",
    url,
    re.IGNORECASE
):
    print(
        "Username:",
        matches.group(1)
    )


# ?: → non-capturing group


# ------------------------------------------
# 15. IMPORTANT FUNCTIONS
# ------------------------------------------

# re.search()
# Find first match

# re.match()
# Match beginning only

# re.fullmatch()
# Entire string

# re.findall()
# Return all matches

# re.finditer()
# Return match objects

# re.split()
# Split by pattern

# re.sub()
# Replace text


# ------------------------------------------
# 16. EXAMPLES
# ------------------------------------------

re.findall(
    r"\w+",
    "Hello Python"
)

# ['Hello', 'Python']


re.sub(
    r"\d",
    "#",
    "abc123"
)

# abc###


re.split(
    r"\s+",
    "Hello   World"
)

# ['Hello', 'World']


# ==========================================
# END OF NOTES
# ==========================================



"(/d/d)"