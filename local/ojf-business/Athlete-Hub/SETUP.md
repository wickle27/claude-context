# Setting up OJF Athlete Hub — do this once

This app is built and tested, but it needs two accounts only you can create (I can't create accounts on your behalf). Follow these steps in order. None of them require you to understand the code — just copy/paste what's shown.

Takes about 20–30 minutes. If you get stuck on any step, tell Claude Code exactly what you see on screen and it'll walk you through it.

---

## 1. Create your Supabase project (the database + login system)

1. Go to [supabase.com](https://supabase.com) and sign up (free).
2. Click **New Project**.
   - Name: `ojf-athlete-hub`
   - Database password: click "Generate a password", then **save it somewhere safe** (a password manager). You won't need to type it again, but keep it in case you ever need direct database access.
   - Region: pick the one closest to Ohio (e.g. `us-east-1`).
3. Wait ~2 minutes for the project to finish setting up.
4. In the left sidebar, go to **Project Settings → Data API**. Copy the **Project URL** — you'll paste it in step 4 below.
5. On the same settings area, go to **API Keys**. Copy the **anon / public** key AND the **service_role** key. Save both somewhere safe (a password manager). **The service_role key is sensitive — never paste it into chat, a text message, or anywhere public.**
6. Go to **Authentication → Sign In / Providers → Email**. Turn **off** "Allow new users to sign up" (this app is invite-only — nobody should be able to create their own account).
7. Go to **Authentication → URL Configuration**. You'll come back and set the **Site URL** here once your Netlify site exists in step 3 below — leave it as-is for now.

## 2. Run the database setup

1. In Supabase, go to the **SQL Editor** (left sidebar).
2. Open the file `supabase/migrations/0001_init.sql` in this project folder, copy its entire contents, paste into a new SQL Editor query, and click **Run**.
3. Do the same with `supabase/migrations/0002_rls_policies.sql` — paste and **Run**. (Order matters: 0001 first, then 0002.)
4. You should see "Success. No rows returned" after each. If you see a red error instead, stop and send Claude Code the exact error text.

## 3. Put the code on GitHub and connect it to Netlify

1. If you don't already have a GitHub account, create one at [github.com](https://github.com) (free).
2. Tell Claude Code "push Athlete-Hub to GitHub" and it'll create the repository and push the code for you (it'll ask for your confirmation first).
3. Go to [netlify.com](https://netlify.com) and sign in (you may already have an account from your quiz site — either works, or use a new one, your call).
4. Click **Add new site → Import an existing project → Deploy with GitHub**, and pick the `Athlete-Hub` repository.
5. Build settings should auto-fill from `netlify.toml` in this project (build command `npm run build`, publish directory `dist`) — just click **Deploy**.
6. It will fail on the first deploy — that's expected, because it doesn't have your Supabase keys yet. Continue to step 4.

## 4. Add your Supabase keys to Netlify

1. In your new Netlify site, go to **Site configuration → Environment variables**.
2. Add three variables:
   | Key | Value |
   |---|---|
   | `VITE_SUPABASE_URL` | the Project URL from step 1.4 |
   | `VITE_SUPABASE_ANON_KEY` | the anon/public key from step 1.5 |
   | `SUPABASE_SERVICE_ROLE_KEY` | the service_role key from step 1.5 |
3. Go to **Deploys** and click **Trigger deploy → Deploy site**. It should succeed this time.
4. Note the live URL Netlify gives you (something like `ojf-athlete-hub.netlify.app` — you can rename it in Site configuration → Site details if you want a nicer name).
5. Back in Supabase: **Authentication → URL Configuration**, set **Site URL** to that live Netlify URL. This makes password-reset and invite emails link to the right place.

## 5. Create your own coach login

1. Open your live Netlify URL. You'll see the sign-in screen.
2. You can't sign yourself up here (sign-up is off) — instead, go to Supabase **Authentication → Users → Add user → Create new user**. Enter your own email and set yourself a password. Check "Auto Confirm User."
3. Back in the **SQL Editor**, run this one-line command, replacing the email with your own:
   ```sql
   update profiles set role = 'coach' where email = 'your-email@example.com';
   ```
4. Go back to your live URL and sign in with that email/password. You should land on the Coach Dashboard.

## 6. Try the full loop once before telling parents about it

1. As coach: add one test athlete to the roster.
2. Add one exercise to the library, build a workout, assign it to that test athlete.
3. Create a session and mark the test athlete present.
4. Go to **Invite a parent**, enter a second email address you control (e.g. a personal Gmail), link it to the test athlete, send the invite.
5. Check that inbox, follow the invite link, set a password.
6. Log in as that "parent" (use a private/incognito browser window so you stay logged in as coach in your main window) and confirm you can see the test athlete's workout and attendance — and nothing else.
7. Once that works end to end, you're ready to invite real parents.

---

If anything doesn't match what's described here (Supabase or Netlify's UI moves things around sometimes), tell Claude Code what you're actually seeing and it'll adjust the instructions.
