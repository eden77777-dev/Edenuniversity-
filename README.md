# Eden University Student Portal

A static website: a login page and a student record page. No backend, no build step, no dependencies.

## Files
- `index.html` – the whole site (login, student record, styles, scripts, logo)
- `embed-logo.py` – embeds your logo image into `index.html` as base64
- `.nojekyll` – tells GitHub Pages to serve the files as they are

## Login details
- Student ID: `2024010153`
- Password: `Mafuku` (case-sensitive)

## Embed the logo
```
python embed-logo.py your-logo.png
```
This replaces the logo inside `index.html`. Commit the updated file.

## Publish with GitHub Pages
1. Upload these files to the root of your repository.
2. Open **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, pick `main` and `/ (root)`, then save.
4. The site goes live at `https://<username>.github.io/<repository>/`.

Any other static host (Netlify, Cloudflare Pages, a plain web server) also works by serving `index.html`.

## Changing the details
Edit the `USER_ID` and `PASSWORD` constants and the results table in `index.html`.

## Security note
All checking happens in the visitor's browser, so the student ID, password and results are visible to anyone who views the page source. This suits a demo or project. For real student data, use a server-side login.
