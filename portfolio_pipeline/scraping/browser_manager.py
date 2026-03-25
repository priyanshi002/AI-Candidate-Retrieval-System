from playwright.sync_api import sync_playwright
import os


class BrowserManager:
    def __init__(self, headless: bool = False):
        self.headless = headless
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

        # session storage path
        self.storage_path = "data/session.json"

    def start(self):
        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.launch(
            headless=self.headless
        )

        # load existing session if present
        if os.path.exists(self.storage_path):
            self.context = self.browser.new_context(
                storage_state=self.storage_path
            )
        else:
            self.context = self.browser.new_context()

        self.page = self.context.new_page()

        return self.page

    def save_session(self):
        if self.context:
            os.makedirs("data", exist_ok=True)
            self.context.storage_state(path=self.storage_path)

    def close(self):
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()