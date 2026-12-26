# One Piece local card board

Browse One Piece cards with TCGplayer reference prices, list your cards for sale, and request cards you want.
There is no checkout: buyers contact sellers and arrange the trade themselves.

## Set up (about 15 minutes)
1. **Create a GitHub repo** and upload everything in this folder (keep the folder structure, including `.github`).
2. **Create a free Supabase project** at supabase.com. Open *SQL Editor*, paste `supabase.sql`, and run it.
3. In Supabase, open *Project Settings > API*. Copy the **Project URL** and the **anon public key**.
   Paste them into `CONFIG` near the top of the script in `index.html`. The anon key is safe to publish; never use the service_role key.
4. In Supabase, *Authentication > URL Configuration*: set Site URL to your GitHub Pages address (step 6).
5. In GitHub, open *Actions > Update card data > Run workflow* to load the cards. It then refreshes every night.
   (*Settings > Actions > General > Workflow permissions* must allow read and write.)
6. In GitHub, *Settings > Pages*: deploy from branch `main`, folder `/ (root)`. Your site goes live at `https://YOUR-NAME.github.io/REPO-NAME/`.

## Notes
- Card data and prices come from the community mirror tcgcsv.com. Prices update about once a day and are for reference only.
- This site is not affiliated with TCGplayer or Bandai. Check tcgcsv.com's terms before opening the site to a wide audience.
- Signed-in members see listings and seller contact details. Visitors can only browse cards.
- To remove a bad listing, delete the row in Supabase *Table Editor*.
