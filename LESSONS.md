# Learning Claude Code with a food recommender

Run the app: `python3 app.py "telur, mentega, garam"`
Run the tests: `python3 -m unittest`

Tick a stage when its "Done when" is true. Ask Claude for help at any point.

## [ ] Stage 1: Basics
- [ ] Ask: `explain @recipes.py to me like I'm new to Python`
- [ ] Type `! python3 app.py "telur, mentega"` and see that nothing matches
- [ ] Ask Claude to show recipes you're close to making and which ingredients are missing, with a test
- [ ] While Claude is working, press Esc to interrupt, then tell it to continue
- [ ] Type `/clear`, then `/resume` to return to the earlier conversation

Done when: the app shows missing ingredients and the tests pass.

Notes:

## [ ] Stage 2: Project memory
- [ ] Run `/init` and read the `CLAUDE.md` it writes
- [ ] Add your food rules (diet, allergies, cuisine) with `/memory` or by editing the file
- [ ] Start a fresh session and check that Claude follows them

Done when: a fresh session follows a rule you wrote.

Notes:

## [ ] Stage 3: Control
- [ ] Press Shift+Tab until you reach plan mode
- [ ] Plan AI suggestions that run `claude -p` with your existing login, using fake replies in tests
- [ ] Correct something in the plan before approving it
- [ ] Look at `/permissions` and add one allow rule and one deny rule
- [ ] Make a small change you don't want, then undo it with `/rewind`

Done when: the app suggests a food that isn't in the built-in recipes.

Notes:

## [ ] Stage 4: Git and review
- [ ] Ask Claude to create a branch and plant a bug without telling you what it is
- [ ] Run `/code-review` and see whether it finds the bug
- [ ] Run `/security-review`, looking at how typed ingredients reach `claude -p`
- [ ] Fix the problems and merge the branch

Done when: a review catches the planted bug.

Notes:

## [ ] Stage 5: Customizing
- [ ] Create an "add a recipe" skill in `.claude/skills/`
- [ ] Ask Claude to add a hook that runs the tests after each edit
- [ ] Try both in a fresh session

Done when: both work in a fresh session.

Notes:

## [ ] Stage 6: Extending
- [ ] Ask Claude to build a simple web page for the app
- [ ] Have Claude check the page in your browser with Claude in Chrome
- [ ] Look at `/mcp`, then connect and use one MCP server
- [ ] Give a subagent a research task and compare that with asking directly

Done when: you can use the app from a browser.

Notes:

## [ ] Stage 7: Automation
- [ ] Write a script that uses the output of `claude -p`
- [ ] Build saved favorites and a shopping list at the same time in two git worktrees

Done when: both features are merged and the tests pass.

Notes:

## [ ] Stage 8: Capstone
- [ ] Choose, plan, build, review and ship one more feature without guidance

Done when: you use it.

Notes:
