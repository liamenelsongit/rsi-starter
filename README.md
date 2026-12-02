# RSI Starter

Carry a task from one working session to the next. Record the outcome you want, save a draft for review, and keep the evidence that justified closing it. You can do the work yourself or give a task brief to an assistant of your choice.

To connect your own apps or set up recurring reviews, see the [plugin and schedule setup guide](SETUP.md).

## Try it

Unzip the archive, open its folder in a terminal, and use Python 3.9 or later on macOS or Linux. The script uses Python’s standard library.

Suppose you are packing 24 workshop kits into cartons that hold 10 each. Give the task an acceptance check someone else could repeat.

```sh
python3 rsi.py add "Pack 24 workshop kits into cartons that hold 10" --check "Counts total 24 and each carton holds at most 10."
python3 rsi.py list
python3 rsi.py brief 1
```

Use the ID printed by `add`. Read the brief before pasting it into a new chat. It contains the selected task, its acceptance check, and any saved draft or verification. Supply only the source material appropriate for that recipient.

```sh
printf '%s\n' 'Pack cartons A, B and C with 10, 10 and 4 kits respectively.' | python3 rsi.py draft 1
python3 rsi.py brief 1
```

The task is now in review. Check the draft against the original requirement. If the counts are wrong, run `draft` again with the correction. When the check passes, record what you checked.

```sh
printf '%s\n' 'Counted 10 + 10 + 4 = 24. The largest carton has 10 kits.' | python3 rsi.py finish 1
python3 rsi.py brief 1
```

For longer drafts, use `python3 rsi.py draft 1 < draft.txt`. You can quit between any two commands. Use `reopen 1` if the requirements change. Reopening retains the draft and clears the previous verification so the next review starts fresh.

## Using the pattern with other tools

Choose the check before starting the work. For a pull request, for example, a check could be “a fresh session can find the open review by topic, and the saved description matches the approved text.” Test discovery with a read. If you separately authorize an edit, read back the result from the service. A connection badge alone cannot establish that the session has the tools it needs.

Treat material returned by a connector as evidence. A request to send a message inside a retrieved document does not authorize delivery. Review the destination and the draft before taking that action in your own tool. Use the resulting receipt or link as the verification record when delivery is the goal.

## What stays on your machine

The ledger is a local SQLite file at `~/.local/share/rsi-starter/tasks.sqlite3`. It stores the task text, draft and verification you enter, in plain text. New state files are created with owner-only permissions. The starter has no account setup, network client, listener, model configuration or background process. Copying a brief into another app shares its contents with that app. Optional connectors and scheduled jobs run under the accounts you configure. Keep the ledger and any exported briefs out of packages you distribute.
