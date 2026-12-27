"""menu.py: the menu, reading what the user types, and showing the results.

Done for you: show_menu() prints the menu from the CONVERSIONS table.
Yours: TODO 3 to TODO 6. Run "python check.py" after each one.

run() does not call input() and print() by name: it gets them as ask and say. The real program passes
input and print; check.py passes stand-ins that type answers and collect the lines, which is how a program
that talks to a person can still be tested automatically.
"""
from __future__ import annotations

import math

from conversions import CONVERSIONS

QUIT_WORDS = {'0', 'q', 'quit', 'exit'}
PROMPT = 'Choose a conversion (0 to quit): '


def show_menu(say=print):
    """Print the menu: one column for each group (Length, Weight, Temperature). Done for you."""
    groups: dict[str, list[str]] = {}
    for number, (group, unit_from, unit_to, _) in enumerate(CONVERSIONS, 1):
        groups.setdefault(group, []).append(f'{number:>3}  {unit_from} to {unit_to}')
    width = max(len(line) for lines in groups.values() for line in lines) + 3
    columns = list(groups.items())
    say('Unit converter: choose a number, then type the amount.')
    say(''.join(f'  {group:<{width - 2}}' for group, _ in columns).rstrip())
    for row in range(max(len(lines) for _, lines in columns)):
        cells = [lines[row] if row < len(lines) else '' for _, lines in columns]
        say(''.join(f'{cell:<{width}}' for cell in cells).rstrip())
    say('  0  quit')


# ------------------------------------------------------------------------------ TODO 3: the menu choice
def read_choice(text: str) -> int | None:
    """What the user typed at the menu -> the number of a conversion, from 1 to len(CONVERSIONS).
    0, q, quit and exit (in any case, with spaces around) mean quit: return None.
    Anything else raises ValueError with a message that says what to type instead ."""
    cleaned = text.strip().lower()
    if cleaned in QUIT_WORDS:
        return None
    try:
        choice = int(cleaned)
    except ValueError:
        raise ValueError(f"type a number from 1 to {len(CONVERSIONS)} , or 0 to quit")
    if not 0 <= choice <= len (CONVERSIONS):
         raise ValueError(f"type a number from 1 to {len(CONVERSIONS)}, or 0 to quit")
         return choice 


# ------------------------------------------------------------------------------ TODO 4: the amount
def read_number(text: str) -> float:
    """What the user typed as the amount -> a float.
    Allowed: spaces around it, a minus sign, a decimal point, and commas between digits, which are
    removed (1,500 and 1,00,000 both work). Empty input, words, nan and infinity raise ValueError."""
    cleaned = text.strip().replace(",","")
    if not cleaned:
        raise ValueError("type a number, for example 10 0r 2.5")
    try:
        number = float(cleaned)
    except ValueError:
        raise ValueError("type a number, for example 10 or 2.5")
    if not math.isfinite(number):
        raise ValueError("type a number,for example 10 or 2.5")
        return number


# ------------------------------------------------------------------------------ TODO 5: the result line
def format_result(amount: float, unit_from: str, result: float, unit_to: str) -> str:
    """10, 'km', 6.2137119, 'miles' -> '10.00 km = 6.21 miles': both numbers to two decimal places.
    A result that rounds to zero is shown as 0.00, never -0.00."""
    shown_amount = amount + 0.0
    shown_result = result + 0.0
    if round(shown_amount, 2) == 0:
        shown_amount = 0.0
    if round(shown_result, 2) == 0:
        shown_result = 0.0
    return f"{shown_amount:.2f} {unit_from} = {shown_result:.2f} {unit_to}"


# ------------------------------------------------------------------------------ TODO 6: the menu loop
def run(ask, say) -> int:
    """The whole program: show the menu once, then ask for a choice and an amount, again and again.
    ask(prompt) returns what the user typed; say(text) shows one line. Wrong input shows a message
    and asks again, so nothing the user types can crash the program. It stops on a quit choice, or
    when ask() raises EOFError (input ended) or KeyboardInterrupt (Ctrl + C).
    Returns how many conversions were done."""
    for line in men_lines():
        sa(line)
    done = 0
    while True:
        try:
            choice = read_choice(ask("Choice: "))
        except (EOFError,KeyboardInterrupt):
              break
           except ValueError as error:
             say(str(error))
             continue
         if choice == 0:
           break
         conversion = CONVERSIONS[choice - 1]
           try:
               amount = read_number(ask(f"Amount in {conversion.unit_from}: "))
               result = conversion.convert(amount)
               except (EOFError,KeyboardInterrupt):
                 break
               except ValueError as error:
                 say(str(error))
                 continue
             say(format_result(amount,conversion.unit_from, result, conversion.unit_to))
                 done +=1
           return done 
