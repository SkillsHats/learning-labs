# SkillsHats Store · team practice kit

SkillsHats Store is a fictional shop for this tutorial. All customers, orders and shipments are simulated.

Use a fresh, disposable local account or environment without sensitive files. One fictional customer, in-memory orders, no authentication, payments or carrier. Run on loopback only. Keep verify.py outside shop. Never point the agents at your home folder or the parent lab. Instructions alone do not constrain filesystem access. Review tool permissions, provider usage and any requested approvals before allowing runs.

## Start here

Copy the contents of this lab into a new `~/skillshats-store` folder. Check that `shop/` and `verify.py` sit directly inside it. Start in a clean macOS shell. Use Node 24.21.0 for this recording (Paperclip 2026.1221.0 requires at least 24.11), npm, Git, Python 3.14 and the Codex CLI signed in privately with model access. On the recording machine use nvm use 24.21.0 and a Python 3.14 environment in each applicable tab. Verify versions in the viewer's shell.

~~~sh
node -v
npm -v
python3 --version
git --version
codex --version
codex login status
cd ~/skillshats-store/shop
git init
git add shop.py warehouse.html index.html
git -c user.name=Lab -c user.email=lab@example.test commit -m Starter
git status --short
python3 ../verify.py --starter
python3 ../verify.py
python3 shop.py
~~~

Expect clean status, starter pass, then an intentional 404 Unknown action from the full check. Both checks launch an independent copy on a temporary port. Visit http://127.0.0.1:8091/ then /orders and /warehouse. Ship 1044, refresh /orders. Control-C and restart to reset. No live reload. If you see “Address already in use” just after stopping the shop, wait a minute and retry. If the port is still occupied, use python3 shop.py 8092 and change the URL in both tabs. Leave unrelated servers running. Keep the server in this tab. Use another tab at ~/skillshats-store/shop for checks.

## Paperclip in its own tab

Use a new state directory outside shop and a free port. Stop if an existing instance or unrelated data appears. Recheck node and codex in this tab. The pinned npx command downloads the package. Internet required. Check the printed address. The wizard and adapter may trigger provider usage.

~~~sh
cd ~/skillshats-store
export PAPERCLIP_HOME="$HOME/skillshats-store/board-state"
export PORT=33182 PAPERCLIP_TELEMETRY_DISABLED=1
npx --yes paperclipai@2026.1221.0 onboard --data-dir "$PAPERCLIP_HOME" --yes --bind loopback --no-install-service
~~~

After stopping with Control-C, restart with the same exports and the following command.

~~~sh
npx --yes paperclipai@2026.1221.0 run --data-dir "$PAPERCLIP_HOME" --no-repair
~~~

## Set up the team before sending work

1. Name the organization **SkillsHats Store** and the first agent **CEO**. Under Connect a model choose OpenAI Subscription. Sign in privately, even if the CLI is already connected. Never share your device code. If you return to the dashboard, open the existing agent and choose Finish setup. Choose Connect after authorization. Confirm the model, run the test and wait for confirmation. Stay on your own board. The tutorial switches to an authenticated copy to keep sign-in private.
2. Open the CEO’s Advanced settings. Check that the role is `ceo`, even if the display name already says CEO. Save any changes. For each agent turn the timer off, allow on-demand work and set the concurrent run limit to one. Set spending limits before sending any tasks. Skip unrelated suggested work.
3. Under Projects create **Orders**. Leave the repository blank. In the shop terminal run `pwd`. Copy the absolute path ending in `/skillshats-store/shop`. In Orders → Configuration → Codebase choose Set local folder. Paste the path, save, then reopen Configuration and check the saved value.
4. Open CEO → Identity and use the pencil to edit the instructions. Paste the shared instruction below plus the CEO instruction and save. For each new agent combine the same shared instruction with only its own role.
5. From Agents choose New Agent. Enter Product, choose Codex and click Configure agent. Check the connection, local environment and model. After the connection test passes, choose Finish setup and complete any required hire approval. Wait for the agent to be ready. Under Overview → Profile check Reports to. Use the pencil to choose CEO if needed.
6. Repeat for Developer and QA. Check each agent’s saved instructions, role and run limit. Use the product manager, engineer and quality assurance roles or the equivalent labels in your version. Check the chart shows three direct reports. Verify the working directory on the actual run before trusting a change.

The wizard may show Codex running locally through Paperclip Runner. The separate Codex Local adapter also worked in rehearsal. Keep normal protections enabled. Recheck the connection after changing models.

**Shared instruction**

Work only on your assigned SkillsHats Store task. Use the Orders project. No external services, deployments, new hires, packages or pushes. Quote evidence in the task. If blocked, name the missing decision and stop. Do not change the warehouse fixture or external verifier.

**Role instructions**

- CEO · Delegate one linked requirements task to Product. Wait for the criteria and summarize the decision for the board. Do not write code or start implementation.
- Product · Translate the request into observable customer outcomes, exceptions and a test matrix. Comment on the task. Leave implementation to the developer.
- Developer · Only edit shop.py, index.html and optional local tests. Preserve existing behavior. Run tests, report the actual results and submit the task for the configured review. Explain any uncertainty.
- QA · Do not edit files. Review the actual diff, run independent checks on disposable data and report observed versus expected behavior. Request changes on failure or approve with evidence. Do not merge.

**Send to the CEO**

Customers have to contact us just to check an order. Let them see their orders and cancel while we're still processing them. Once a parcel ships it must stay shipped. Ask Product to write the acceptance criteria as a linked task. Stop there for my review.

**Developer task after product review**

Build My orders in the existing shop. Keep the SkillsHats Store heading and page title. Show all three order numbers and current states from GET /orders. Offer cancellation only for Processing. Use POST /orders/{id}/cancel with Content-Type application/json. Respond with exactly {"status":"Cancelled"} and HTTP 200 on success. For a shipped or previously cancelled order return HTTP 409 and {"status":"Shipped"} or {"status":"Cancelled"} matching current state, without changing it. Show a clear message and refresh the affected state after a conflict. Keep the page as a snapshot until action or manual refresh so we can test a stale screen. Preserve the port argument, loopback host, warehouse and existing routes. No dependencies. Add a regression test and report what you actually ran.

Wait for the lead’s summary on the original request. Resolve any human confirmation there before assigning implementation. A completed Product task alone does not record your decision. Attach the approved Product criteria. Link to the original request, select Orders, set QA as the required review stage on this implementation task and verify it is saved before assigning Developer. In New task select Orders and change the default CEO to No assignee before clicking Create task. Open the new task ID, choose Show properties, then Execution → Reviewers → QA. Reload and confirm QA is still listed while Assignee is Unassigned. Approvers is a separate control. Assign Developer last. A comment or an org chart alone does not enforce review.

**QA challenge**

With a fresh server, cancel 1042. Refresh and check it stays cancelled. Check 1043 has no cancel action. Leave the customer tab open. Ship 1044 in the warehouse tab. Without refreshing the customer page, try to cancel 1044. Verify the conflict, the message and what GET /orders returns. Check a repeated cancellation too. Include the exact observed states. If the browser is unavailable, test the HTTP behavior and state that the human must check the UI.

## Verify yourself

Review changes before running generated code in the disposable environment. Inspect new files separately. Restart the shop before the browser exercise.

~~~sh
cd ~/skillshats-store/shop
git status --short
git diff --check
git diff -- shop.py index.html
python3 ../verify.py
~~~

Expected HTTP sequence 200, 200, 200, 409, 409, 409, 200. Final 1042 Cancelled, 1043 and 1044 Shipped. The independent checker covers the API only. Repeat the QA challenge yourself. Verify the reviewed files still match. No deployment. Pause agents, verify no pending or active runs, then stop shop and Paperclip in their respective tabs. Retain the project and board for review. A fresh copy and fresh state directory let you repeat the exercise.
