# CloudDesk Troubleshooting & FAQ

## I can't log in

1. Double-check you're using the email address you signed up with (not a teammate's).
2. Click "Forgot password" on the login page to reset it — reset links expire after 1 hour.
3. If you use SSO (Business plan only) and it's failing, ask your workspace Admin to check the SSO configuration under **Workspace Settings → Security**.
4. Still stuck? Clear your browser cache or try an incognito window — stale session cookies are a common cause.

## Cards or boards aren't loading

This is almost always a browser caching issue or a temporary sync delay. Try:
1. Refreshing the page (Ctrl+R / Cmd+R).
2. Checking status.clouddesk.example.com for any ongoing incident.
3. Logging out and back in.
If the issue persists more than 10 minutes, contact support with your workspace name and approximate time the issue started.

## Attachments won't upload

Check the file size against your plan's limit (10 MB Free, 25 MB Pro/Business). Files above the limit will show a "File too large" error. If the file is within the limit and still fails, try a different browser — some corporate firewalls block certain upload domains.

## Notifications aren't arriving

1. Check **Profile Settings → Notifications** to confirm they aren't set to "Off."
2. Check your email spam folder for messages from notifications@clouddesk.example.com.
3. If using Slack notifications, confirm the CloudDesk Slack app is still authorized in your Slack workspace's App directory — Slack tokens can expire after long periods of inactivity.

## I accidentally deleted a card or board

Deleted cards go to the project's Trash (accessible via the board's "..." menu) and are recoverable for 30 days. Deleted boards go to Workspace Trash under **Workspace Settings → Trash**, also recoverable for 30 days. After 30 days, deletion is permanent.

## How do I export my data?

Go to **Workspace Settings → Export**. You can export all boards as CSV or JSON. Business plan workspaces can also schedule automatic weekly exports to a connected Google Drive or Dropbox folder.

## Is there an API?

Yes — see the API reference document for authentication and available endpoints. API access is available on all plans, but rate limits are lower on Free (60 requests/hour vs. 1,000 requests/hour on Pro/Business).
