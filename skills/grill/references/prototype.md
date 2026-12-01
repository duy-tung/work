# Prototype

A prototype is throwaway code that answers one question. The question decides its shape.

| The question | Build |
|---|---|
| Does this logic or state model behave right? | One self-contained HTML file or script that pushes the model through the hard cases, with buttons or steps a non-developer can drive, showing the full state after every action. |
| What should this look like? | Several clearly different variations on one throwaway route or page, switched by a URL parameter or a key, so the user compares them side by side. |
| Which approach is faster or simpler? | The smallest runnable version of each approach, and one measurement that compares them. |

Rules:

1. Name it so anyone can see it is a prototype, and put it next to the code it is for.
2. One command or one double-click starts it.
3. No persistence unless persistence is the question. A scratch database or file gets a "prototype, wipe me" name.
4. Only what makes it runnable: no tests, no polish, no abstractions.
5. Show the state after every action or variant switch.
6. When the question is answered, write down the verdict and the question it settled (in the spec, the ticket or a commit message), fold the decision into the real code, and delete the prototype or keep it on a throwaway branch.
