from playwright.sync_api import Page
import os
import time


class ResumeDownloader:
    def __init__(self, page: Page, download_dir: str = "data/resumes"):
        self.page = page
        self.download_dir = download_dir
        os.makedirs(self.download_dir, exist_ok=True)

    def download_resume(self, filename: str) -> str:
        try:
            print("Starting resume download...")

            # 🔹 STEP 1 — Find visible "More actions"
            buttons = self.page.locator("button[aria-label='More actions']")
            count = buttons.count()

            visible_button = None

            for i in range(count):
                btn = buttons.nth(i)
                if btn.is_visible():
                    visible_button = btn
                    break

            if not visible_button:
                raise Exception("No visible 'More actions' button found")

            visible_button.scroll_into_view_if_needed()
            time.sleep(1)

            # 🔹 STEP 2 — Click More (force)
            visible_button.click(force=True)

            # 🔥 STEP 3 — Stabilization wait
            time.sleep(2)

            # 🔹 STEP 4 — Try interaction multiple times
            for attempt in range(3):
                print(f"Trying to click 'Save to PDF' (Attempt {attempt+1})")

                options = self.page.locator("span:has-text('Save to PDF')")
                opt_count = options.count()

                for i in range(opt_count):
                    opt = options.nth(i)

                    if opt.is_visible():
                        try:
                            with self.page.expect_download(timeout=20000) as download_info:
                                opt.click(force=True)

                            download = download_info.value

                            file_path = os.path.join(self.download_dir, f"{filename}.pdf")
                            download.save_as(file_path)

                            print(f"Downloaded: {file_path}")
                            return file_path

                        except Exception:
                            pass

                time.sleep(1)

            raise Exception("Failed to click 'Save to PDF' after retries")

        except Exception as e:
            print(f"Download failed: {e}")
            return None