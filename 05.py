from collections import deque
from itertools import chain, product
import re

with open("05.in", "r") as f:
    buttons = f.readline().strip().split()    

def append(screen, value):
    if screen == 0:
        return int(value)
    
    return int(str(screen) + str(value))

def backspace(screen):
    if screen <= 9:
        return 0
    
    return int(str(screen)[:-1])

BUTTONS = [
    (re.compile(r"\[(\d+)\]"), append),
    (re.compile(r"\[\*(\d+)\]"), lambda screen, value: screen * int(value)),
    (re.compile(r"\[/(\d+)\]"), lambda screen, value: screen // int(value)),
    (re.compile(r"\[(\d+)->(\d+)\]"), lambda screen, to_be_replaced, by: int(str(screen).replace(to_be_replaced, by))),
    (re.compile(r"\[oct\]"), lambda screen: int(format(screen, "o"))),
    (re.compile(r"\[bksp\]"), backspace),
]

def press(value, button, safety_net=False):
    for pattern, handler in BUTTONS:
        if match := pattern.fullmatch(button):
            new_value = handler(value, *match.groups())
            if safety_net:
                return new_value if new_value <= 9999 else value
            else:
                return new_value
            
possible_btn_pushes = chain.from_iterable(
    product(buttons, repeat=n) for n in (1, 2, 3)
)
possible_display_numbers = set([0]) # no buttons pushed equals 0
for button_pushes in possible_btn_pushes:
    screen = 0
    for button_pushed in button_pushes:
        screen = press(screen, button_pushed)
        
    possible_display_numbers.add(screen)

print(sum(possible_display_numbers))

queue = deque([0])
visited = set([0])
while queue:
    value = queue.popleft()
    for button in buttons:
        new_value = press(value, button, safety_net=True)
        if new_value not in visited:
            visited.add(new_value)
            queue.append(new_value)
            
print(sum(visited))