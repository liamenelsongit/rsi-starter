# Plugins and schedules

RSI Starter stores your tasks. An assistant with tool support can read a brief, look up records in apps you connect, and help draft the work. Your operating system can put recurring reviews in the ledger. Each part can be used independently.

## Connect your apps

Open the starter folder in a terminal. If you already use an assistant with an MCP connector menu, add the services below there. MCP (Model Context Protocol) is how a service makes tools available to the assistant. Sign in with your own account and give it the access needed for your task.

For a terminal setup, install OpenCode, choose a provider in your own installation, and run `opencode --version`. To connect GitHub for read-only lookups, run the following from the starter folder. [OpenCode installation](https://opencode.ai/docs/) · [GitHub server and authentication options](https://github.com/github/github-mcp-server/blob/main/docs/remote-server.md)

```sh
opencode mcp add github --url https://api.githubcopilot.com/mcp/readonly
opencode mcp list
```

The add command prints the configuration file it updated. OpenCode 1.19 can choose your user configuration when the folder has no project config. For a project-only connection, put the server entry in a local project config following the versioned guide below.

If sign-in is required, use `opencode mcp auth github` on OpenCode 1.x, or open `/mcps` and select GitHub on 2.x. If your host requires a registered OAuth client or a token, follow the provider's instructions and store credentials in your host's private settings. Open a **new chat in this folder** and ask it to find a known pull request by topic. Compare the returned URL against GitHub. [OpenCode 1.x MCP guide](https://opencode.ai/v1/docs/mcp-servers/) · [OpenCode 2.x MCP guide](https://opencode.ai/docs/mcp-servers/)

| What you want | How to connect it | First check |
| --- | --- | --- |
| Today's calendar | Use Google's personal setup or enable the Calendar MCP API in your own project. Configure OAuth for your client and add the Calendar endpoint from the [Calendar setup guide](https://developers.google.com/workspace/calendar/api/guides/configure-mcp-server). | Ask for the time and title of your next event in your time zone. Compare it with your calendar. |
| Gmail, Drive, Docs, Sheets or Slides | Choose the service in [Google's Workspace setup table](https://developers.google.com/workspace/guides/configure-mcp-servers). Each has its own endpoint and access requirements. | Find a test email by subject, or read a known heading or cell from a file you own. |
| Slack | Use a supported client or register a Slack app for your workspace. Configure its OAuth client and the remote endpoint following [Slack's setup guide](https://docs.slack.dev/ai/slack-mcp-server/connect-to-harnesses/). Your workspace may require admin approval. | Find a message in a channel you can access and open its permalink. |
| Figma | Add the remote server at `https://mcp.figma.com/mcp` and sign in through the [Figma setup guide](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/). | Give the assistant a file link you can open and ask it to identify a specific frame. |

**Use a connector with a task.** Run `python3 rsi.py brief 1` (substitute your task ID) and give the brief to your assistant. For example, ask it to use Calendar to find the next project check-in and draft a three-item agenda. Save the reviewed text with `python3 rsi.py draft 1 < agenda.txt`. Sending an invitation is a separate action you can authorize in your calendar tool.

## Install additional OpenCode plugins

Plugins add features to the assistant itself, such as desktop notifications. Choose a package that supports your OpenCode version, review its publisher and installation instructions, and use its published package name and version in place of `PACKAGE@VERSION`. [Plugin directory](https://opencode.ai/v1/docs/ecosystem/#plugins)

| Version | Install | Verify |
| --- | --- | --- |
| OpenCode 1.19 | From the project folder, run `opencode plugin PACKAGE@VERSION`. | Reopen the project and try the feature described by its publisher. [1.x plugin guide](https://opencode.ai/v1/docs/plugins/) |
| OpenCode 2.x | Run `opencode plugin add PACKAGE@VERSION` for a global install. For project-only installation, add the package to the project's `plugins` array in `opencode.jsonc`. | Check the global install with `opencode plugin list`, or open a fresh project session to test a project plugin. [2.x plugin guide](https://opencode.ai/docs/plugins/) |

## Schedule recurring reviews

These examples add a task at 9 am each weekday and a weekly review at 4 pm on Friday, in the scheduling machine's local time. They work on macOS or Linux with cron enabled and the machine awake at the scheduled time. Reading your calendar and scheduling a review are separate features. A scheduled ledger entry needs only Python.

1. From the starter folder, run `command -v python3` and `pwd -P`. Keep the absolute executable and folder paths. Use a stable folder so the schedule survives moving a download.
2. Run the command below once, replacing both paths. Then run `python3 rsi.py list` and check that the new task appears.

   ```sh
   "/absolute/path/to/python3" "/absolute/path/to/rsi-starter/rsi.py" add "Daily review" --check "Choose today's priority and record the next action."
   ```

3. Run `crontab -e` and **append** the following two lines, using the same paths as in step 2. Keep the quotes around paths that contain spaces. Save the file.

   ```cron
   0 9 * * 1-5 "/absolute/path/to/python3" "/absolute/path/to/rsi-starter/rsi.py" add "Daily review" --check "Choose today's priority and record the next action."
   0 16 * * 5 "/absolute/path/to/python3" "/absolute/path/to/rsi-starter/rsi.py" add "Weekly review" --check "Review open tasks and record which ones carry into next week."
   ```

4. Run `crontab -l` to verify both entries. After the next scheduled time, run `python3 rsi.py list` to verify delivery. To change the cadence or stop a review, edit just its line with `crontab -e`.

The scheduled commands create local tasks. You decide when to open a brief, call a connector, or send a draft. Keep your own tokens, calendar contents, task database and review outputs in your private workspace.
