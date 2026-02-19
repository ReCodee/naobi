from playwright.sync_api import sync_playwright


def fill_campaign_form():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        site_url = "http://0.0.0.0:8000/test1.html"
        
        # Handle dialog before it appears
        page.on("dialog", lambda dialog: dialog.accept())
        
        # Navigate to the form
        page.goto(site_url)
        page.wait_for_load_state("networkidle")
        
        # Step 1: Campaign Name and Objective
        page.locator('.form-step.active .form-group').nth(0).locator('input').fill('Summer Sale Campaign 2026')
        page.locator('.form-step.active .form-group').nth(1).locator('select').select_option('Lead Generation')
        page.locator('.form-step.active .next-btn').click()
        
        # Step 2: Target Audience
        page.locator('.form-step.active .form-group').nth(0).locator('input').fill('18-35')
        page.locator('.form-step.active .form-group').nth(1).locator('input').fill('United States')
        page.locator('.form-step.active .form-group').nth(2).locator('input').fill('Technology, Gaming, Sports')
        page.locator('.form-step.active .next-btn').click()
        
        # Step 3: Budget and Dates
        page.locator('.form-step.active .form-group').nth(0).locator('input').fill('500')
        page.locator('.form-step.active .form-group').nth(1).locator('input').fill('2026-02-15')
        page.locator('.form-step.active .form-group').nth(2).locator('input').fill('2026-03-15')
        page.locator('.form-step.active .next-btn').click()
        
        # Step 4: Additional Notes and Submit
        page.locator('.form-step.active textarea').fill('This is a test campaign created via Playwright automation.')
        page.locator('.submit-btn').click()
        print("Form submitted successfully.")
        
        # Keep browser open briefly to see result
        page.wait_for_timeout(2000)
        
        browser.close()


if __name__ == "__main__":
    fill_campaign_form()
