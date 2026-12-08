# Project A — Excel to Web Form Automation

**Student:** Aman Riyajuddin Ansari  
**Enrollment:** 2410040306  
**Project type:** Authorized browser automation

## Run the project

1. Extract this ZIP file.
2. Open the extracted `Excel-Web-Form-Automation` folder in VS Code.
3. Open Terminal → New Terminal and select PowerShell.
4. Run this single command:

```powershell
.\run.ps1
```

The script creates a Python virtual environment, installs dependencies, installs Playwright Chromium, creates a sample workbook if missing, and starts the application. Internet access is needed for the first setup.

## Excel format

The first worksheet must have these exact column headers:

`Name`, `Email`, `Phone`, `Message`

A sample workbook is included at `data/sample.xlsx`. The app can also open a workbook selected through the file picker.

## Default safe mode

The default configuration uses the included local demo page and `test_mode: true`. The browser fills each record but does not submit it. Results are recorded in `logs/results.csv`; activity is recorded in `logs/automation.log`.

## Configure an authorized live website

Only use a website and account you are authorized to access. In `config.json`:
- Set `site_mode` to `live`.
- Set `target_url` to the approved form URL.
- Update `field_selectors` to match the site's actual form fields.
- Update `submit_selector` and `success_selector`.
- Keep `test_mode` set to `true` while testing selectors. Only change it after validating the workflow.

The program pauses for manual sign-in if needed. Do not store credentials in the workbook or source code. Do not bypass CAPTCHA, MFA, access restrictions, or anti-bot controls. Follow the website's terms and request limits.

When live submission mode is enabled, every record requires typing `YES`. If the success indicator is not detected, the row is marked `UNCERTAIN`, automation stops, and the website must be checked manually before any retry. This avoids unsafe duplicate submissions.

## Stop and recovery

Close the browser or press `Ctrl+C` in the terminal to stop. Review `logs/results.csv` and verify the website before restarting. Do not automatically retry rows marked `UNCERTAIN`.
