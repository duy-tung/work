# Break it on purpose, safely

A check you have never seen fail proves nothing. Break the code once, watch the check catch it, then put everything back exactly as it was. Uncommitted work in the tree must come through untouched.

1. Save the starting state: `git diff > <temp dir>/before.diff`. If the file you will break is untracked, also copy it into the temp dir.
2. Make the break as one small edit with your file-editing tool: remove a guard, swap two steps, change a boundary.
3. Run the check. It must fail, for the reason the break predicts.
4. Reverse exactly that edit with the same tool.
5. Compare: `git diff | cmp - <temp dir>/before.diff`, and `cmp` any untracked file against its copy. A difference means the tree did not come back: stop and tell the user before anything else.

Undo only by reversing your own edit. `git checkout`, `git restore`, `git stash` and `git reset` also wipe the uncommitted work, so they are never used for this.
