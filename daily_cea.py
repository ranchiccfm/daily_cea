from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        # Headed browser + slow motion (1 sec per action)
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        context = browser.new_context()

        # 1. Add your cookie here
        context.add_cookies([{
            "name": "JSESSIONID",  # replace if different
            "value": "F35F465D42EF83F74688BBF671BE087F",
            "domain": "npdms.gov.in",
            "path": "/",
            "httpOnly": True,
            "secure": True
        }])

        # 2. Open page directly (session already active)
        page = context.new_page()
        page.goto("https://npdms.gov.in/dgr/dailyCoalForm")

        # 3. Example: select station from dropdown
        page.select_option("select#stationDropdown", "STATION_CODE")  #find field ( PAUSE ) !!

        # 4. Example: fill text fields
        page.fill("input[name='coal_quantity']", "5000")
        page.fill("input[name='remarks']", "Trial run - no submit")

        print("✅ Trial run complete (no submit)")
        input("Press Enter to close browser...")  # Keep browser open
        browser.close()

if __name__ == "__main__":
    run()
