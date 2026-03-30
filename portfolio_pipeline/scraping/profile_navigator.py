from playwright.sync_api import Page
import time


class ProfileNavigator:
    def __init__(self, page: Page, browser_manager):
        self.page = page
        self.browser_manager = browser_manager

    def open_profile(self, url: str, max_retries: int = 3):
        for attempt in range(max_retries):
            try:
                print(f"Opening profile: {url} (Attempt {attempt+1})")

                # 🔹 Navigate to profile
                self.page.goto(url, timeout=60000)

                # 🔹 Wait for base DOM
                self.page.wait_for_selector("main", timeout=15000)

                # 🔴 Handle login
                if self._is_not_logged_in():
                    print("⚠️ Not logged in. Redirecting to login page...")
                    self.page.goto("https://www.linkedin.com/login")

                    self._handle_manual_login()

                    # 🔹 Save session after login
                    self.browser_manager.save_session()

                    print("🔁 Returning to profile after login...")

                    # 🔹 Re-navigate to profile
                    self.page.goto(url, timeout=60000)
                    self.page.wait_for_selector("main", timeout=15000)

                # 🔥 Stabilization (critical for dynamic UI)
                time.sleep(1)

                # 🔹 Validate profile
                self._validate_profile_loaded()

                print("Profile loaded successfully")
                return True

            except Exception as e:
                print(f"Error: {e}")
                time.sleep(3)

        return False

    def _is_not_logged_in(self) -> bool:
        url = self.page.url.lower()

        if "linkedin.com/login" in url:
            return True

        if self.page.locator("input[name='session_key']").count() > 0:
            return True

        if "linkedin.com/feed" in url or url.rstrip("/") == "https://www.linkedin.com":
            return True

        return False

    def _validate_profile_loaded(self):
        """
        Balanced validation:
        - Ensure correct page
        - Ensure not login
        - Ensure page is usable (not blank / partial)
        """

        current_url = self.page.url.lower()

        # must be profile URL
        if "/in/" not in current_url:
            raise Exception("Not a profile page")

        # must not be login
        if "login" in current_url:
            raise Exception("Still on login page")

        # wait for basic structure
        self.page.wait_for_selector("main", timeout=10000)

        # ensure page has some visible content (not blank)
        if self.page.locator("body").inner_text().strip() == "":
            raise Exception("Page loaded but empty")

        # small stabilization delay
        self.page.wait_for_timeout(1500)


    def _handle_manual_login(self):
        print("\n👉 ACTION REQUIRED:")
        print("1. Login using email & password")
        print("2. After login, press Enter\n")

        input("Press Enter after login...")

        # Allow UI to stabilize after login
        time.sleep(3)