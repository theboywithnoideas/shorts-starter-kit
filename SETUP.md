# Setup

Got this as a zip? Unzip it, open the folder in Claude Code on your computer, paste the message from `README.md`, and skip to step 2 when you want more.

You only need step 1 to start. Claude does the rest and tells you when it needs you.

## 1. Your own copy (5 minutes)
You need a GitHub account and a Claude plan that includes Claude Code (Pro or higher).
1. Open this repo on GitHub while signed in.
2. Click **Use this template**, then **Create a new repository**. Choose **Private**: your scripts, unposted videos and keys belong in a private copy.
3. [Install the Claude GitHub App](https://github.com/apps/claude/installations/new) and give it access to your copy.
4. Then pick one:
   - **In a Claude project (best for a channel):** make a new project, open its settings, add your copy as its repository, and paste the project message from `README.md` in the project's chat. Claude opens a thread for each video.
   - **In [Claude Code](https://claude.ai/code):** connect GitHub, pick your copy, and paste the Claude Code message from `README.md`.

If Claude asks you to merge a pull request, do it: that is how what it learned reaches the next video.

## 2. Better voices with fish.audio (optional)
There is a free voice that needs no key. For more natural voices:
1. Make an account at [fish.audio](https://fish.audio) and create an API key.
2. In your copy on GitHub: **Settings, Secrets and variables, Actions, New repository secret**. Name `FISH_API_KEY`, value your key. Never paste it in chat.
3. Tell Claude "the fish key is in".

Check their current pricing and terms before you earn money with a free model.

## 3. Uploading from Claude (optional)
Uploading the finished video yourself in the YouTube app is quicker, and lets you add a trending sound. Set this up only if you want Claude to upload after your approval.
1. In [Google Cloud](https://console.cloud.google.com) create a project and enable **YouTube Data API v3**.
2. Set up the OAuth consent screen for external users and publish it to **In production**. In testing mode the login expires after 7 days.
3. Create an OAuth client of type **Web application** with the redirect address `https://developers.google.com/oauthplayground`.
4. Open the [OAuth Playground](https://developers.google.com/oauthplayground), click the gear, tick **Use your own OAuth credentials**, and enter your client id and secret.
5. Authorise the scope `https://www.googleapis.com/auth/youtube.upload` with your channel's account, then exchange the code for a refresh token.
6. Add three repository secrets: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.

Google may keep uploads from a new, unaudited project private. If that happens, switch the video to public in YouTube Studio. Custom thumbnails need a phone-verified channel.

Don't invite anyone to your copy once it holds keys: anyone who can write to it can run the workflows that use them.

## Claude Pro: getting more videos out of it
- Give each video its own chat, or its own thread in a project. Claude's notes about your channel are saved in the repo, so nothing is lost.
- Say everything you want in one message (idea, length, mood, voice or not), and give all your notes on a cut together.
- 2D styles (neon race, promo, 2D cartoon) cost the least. New 3D scenes cost the most.
- If you hit the limit, wait for the reset and say "carry on". Ask Claude to commit first if you see the warning.
- To get later improvements to the engines and tools, say "update the kit" (`npm run -s update`). Your videos and notes stay as they are.
