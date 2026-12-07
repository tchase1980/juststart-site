JUST START PODCAST WEBSITE
==========================

PUT IT ONLINE (about 10 minutes, on a computer)
1. Unzip this file. You'll get a folder called "juststart-site".
2. Go to https://app.netlify.com/drop and sign up (free).
3. Drag the "juststart-site" folder onto the page. Your site goes live straight away
   on a free netlify.app address.
4. Connect your own domain: in Netlify, open the site, go to Domain management,
   click "Add a domain", and follow the steps. You can buy the domain there
   or connect one you already own.

EMAIL SIGN-UPS
- Netlify collects these automatically. To see them, open your site in Netlify
  and go to Forms > newsletter. You can export the list as a CSV file.
- Under Forms > Form notifications you can get an email for each new sign-up.

TIKTOK
- The "Latest clips on TikTok" section uses TikTok's official profile embed.
  It shows your newest videos automatically, so you don't need to update it.
- It only appears once the site is online. If you open index.html straight from
  your computer, you'll just see a link.

ADDING A NEW EPISODE
1. In index.html, copy an <article> block and paste it at the top of the feed.
   Change the date, title, text and links.
2. For the episode article, copy episodes/daniel-gainsford.html, rename it
   (for example episodes/guest-name.html), and update the text.
3. Drag the folder onto Netlify again to update the site
   (Deploys > drag and drop).

STILL TO DO
- Swap the Apple Podcasts and Spotify "Search" links for your show's direct
  links. In index.html, search for "podcasts.apple.com/search" and
  "open.spotify.com/search" and replace them.
