# Automatically confirm noip.com free hosts

[noip.com](https://www.noip.com/) free hosts expire every month.
This script uses [DrissionPage](https://github.com/g1879/DrissionPage) and [GAS](https://script.google.com/home) to automatically renew hosts

 - [DrissionPage](https://github.com/g1879/DrissionPage) is used to automatically navigate No-IP.com to renew the hosts.
 - [GAS](https://script.google.com/home) is used to grab the OTPs from your gmail inbox.
 - Includes automatic reCAPTCHA solving using audio challenge.

This is Project is inspired by [noip-renew](https://github.com/MineFartS/noip-renew) and [GoogleRecaptchaBypass](https://github.com/sarperavci/GoogleRecaptchaBypass)

Part 1 - Google Apps Script API:
-
 - Make a Copy of [this](https://script.google.com/d/1bi5-ZaJqsU68AG7DPTyPQV273J9mjMmGYzeDZlIo1aXqyoF-sWq2TUKg/edit?usp=sharing) Google Apps Script
	 - Open Overview
	 - Click Make a Copy
 - Publish as a web app
	 - Click 'Deploy' in the top right
	 - Click 'New Deployment'
	 - Click on the gear icon next to 'Select Type'
	 - Check 'Web App'
	 - Set 'Execute as' to 'Me (Your email)'
	 - Set 'Who has access to 'Anyone'
	 - Click 'Deploy'
	 - Click 'Authorize access'
	 - Click on your email
	 - Click 'Advanced'
	 - Click 'Go To [Script Name]'
	 - Click 'Allow'
	 - Copy the Web App URL
	  
Part 2 - Configuration
-
 - Install dependencies: `pip install -r requirements.txt`
 - Copy `.env.example` to `.env`: `cp .env.example .env`
 - Edit `.env` file with your credentials:
   - `WEBHOOK_URL`: Paste the Web App URL from Part 1
   - `EMAIL`: Your No-IP Account email
   - `PASSWORD`: Your No-IP Account password

Part 3 - Execution
-
- To run the script, `cd` into the directory with the script files and run `python main.py`
- The script will automatically:
  - Login to No-IP.com
  - Handle 2FA if enabled
  - Navigate to domain renewal page
  - Solve reCAPTCHA if present
  - Confirm domain renewal
