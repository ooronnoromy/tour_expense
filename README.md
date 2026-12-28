# TourCost Pro

An advanced Python web application for calculating and managing tour budgets.

## Features

- Role-based login with super admin, admin, and user access
- Super admin can create administrators and users; administrators can manage standard users
- Create, edit, view, search, and delete tour budgets
- Optional budget targets with remaining and over-budget indicators
- Automatic upcoming, in-progress, and completed trip statuses
- Filter and sort tours by status, travel date, cost, or title
- Private personal-expense ledger for every account
- Filter personal spending by month, category, linked tour, or search text
- Export filtered personal expenses to CSV
- Export a tour's shared expense log to CSV
- Track cash, card, mobile banking, bank transfer, and other payments
- Transport, hotel, food, activities, visa, shopping, and miscellaneous costs
- Tax/service charge percentage
- Emergency/contingency percentage
- Automatic grand total and per-person cost
- Live calculation while filling the form
- SQLite database persistence
- Dashboard summary with live budget-health insights
- Expense ownership controls for safe editing and deletion
- Printable budget page / browser "Save as PDF"
- Dedicated A4 report for each selected tour with complete details and expense records
- Settle up: shows who should pay whom, based on the payments recorded
- Budget pace: compares money spent with how much of the trip has passed
- Day-by-day plan and a shared checklist for every tour
- Insights page with spending by month, category, and tour
- Add an expense from any screen
- Paid by: record when a traveller pays a bill directly, and count it towards their share
- Tour fund balance: money received, spent, and left with the organiser
- WhatsApp reminder for each traveller who still owes money
- Enter a price in another currency with your own exchange rate
- Private monthly limit for personal spending
- Add the trip and its day plan to a phone or computer calendar
- Full database backup download for the super admin
- Share a tour summary by WhatsApp or copied text
- Copy a tour as the starting point for a new one
- Account page for changing your own name and password
- Light and dark themes
- Phone layout with bottom navigation and bottom sheets, installable to the home screen
- Works without outside services: Bootstrap and fonts are bundled
- Integration tests for privacy and expense permissions

## Run on Windows

```bash
cd tour_cost_calculator
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

For production, set a strong application secret before starting the app:

```powershell
$env:TOURCOST_SECRET_KEY = "replace-with-a-long-random-value"
python app.py
```

Run the automated checks with:

```bash
python -m unittest discover -s tests -v
```

## Default super admin

The app creates a super admin automatically on first launch.

- Username: `superadmin`
- Password: `SuperAdmin@123`

Use that account to create additional admin and user accounts from the Users page.

## Optional sample data

Run once before starting the app:

```bash
python seed.py
```

## Project Structure

```text
tour_cost_calculator/
├── app.py
├── wsgi.py                  entry point for a web host
├── seed.py
├── requirements.txt
├── README.md
├── tests/
├── static/
│   ├── style.css            screen design, light and dark, phone layout
│   ├── print.css            A4 report
│   ├── app.js               sheets, tabs, filters, checklist
│   ├── sw.js                offline support (never stores private pages)
│   ├── manifest.webmanifest
│   ├── offline.html
│   ├── fonts/ icons/ vendor/
│   └── travel-hero.webp
└── templates/
    ├── base.html            navigation and the add-expense sheet
    ├── _macros.html         shared pieces (icons, bars, sheets, fields)
    ├── dashboard.html, tour_detail.html, tour_form.html, print_tour.html
    ├── insights.html, personal_expenses.html
    └── login.html, account.html, users.html
```

## Install as an app

Press **Install app** on the sign-in page, in the sidebar, or on the Account page. Chrome and Edge open their own install window. Other browsers show the steps, such as Share, then Add to Home Screen on an iPhone.

- **On the computer that runs the app:** works now at `http://127.0.0.1:5000`, while `python app.py` is running.
- **On phones and other computers:** the site must be online with an `https://` address. The app needs a connection to that site.

## Put it online

### Vercel

1. Push this project to GitHub and import the repository into Vercel. Keep the project root set to the directory containing `app.py` and `requirements.txt`. Vercel detects the Flask app from those files.
2. In **Project Settings → Environment Variables**, add these variables for **Production** and **Preview**:

   ```text
   TOURCOST_DB_PATH=/tmp/tour_costs.db
   TOURCOST_SECRET_KEY=<a long random secret>
   ```

   Generate a secret locally with `python -c "import secrets; print(secrets.token_hex(32))"`. Do not commit the secret.
3. Deploy the latest commit. On function startup, the logs should include `TourCost SQLite database path: /tmp/tour_costs.db`.
4. Sign in with the default super admin account shown below and change its password.

The deployed project files are read-only, so SQLite uses `/tmp`. That directory is temporary and local to a function instance: records can disappear when Vercel replaces an instance and may not be visible from another instance. This setup is for deployment checks and demos. Use a persistent hosted database before relying on it for real records; setting a different SQLite path does not make Vercel storage persistent.

### PythonAnywhere

Any host that keeps files on disk can use the SQLite database file. Steps for PythonAnywhere:

1. Run the app on your computer first and change the `superadmin` password on the Account page.
2. Create a PythonAnywhere account, open **Files**, and upload the project zip.
3. Open a **Bash console** and run `unzip Tour_Cost_Calculate.zip`, then `pip3.13 install --user flask`. Use the same Python version in the next step.
4. Open **Web**, add a new web app, and choose **Manual configuration** with that Python version.
5. Open the WSGI configuration file linked on that page and replace everything in it with this, using your own username:

   ```python
   import sys
   sys.path.insert(0, "/home/YOUR_USERNAME/Tour_Cost_Calculate")
   from wsgi import application
   ```

6. Turn on **Force HTTPS**, then press **Reload**.
7. Open `https://YOUR_USERNAME.pythonanywhere.com` on your phone and press **Install app**.

`wsgi.py` turns debug mode off, creates a private `secret.key`, and allows sign-in only over https. Do not share `secret.key` or `tour_costs.db`.

## Production note

Never put `python app.py` itself on the internet: it is for local use and starts in debug mode. Use `wsgi.py`, replace the default super admin password, and back up `tour_costs.db` often.
