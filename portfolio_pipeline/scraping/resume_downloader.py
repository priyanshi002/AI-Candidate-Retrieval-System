from pathlib import Path
from portfolio_pipeline.utils.logger import get_logger

logger = get_logger()


class ResumeDownloader:
    def __init__(self, page):
        self.page = page

    def _click_more_actions(self):
        """
        Robust click for 'More' button
        """

        try:
            # try direct aria label first
            btn = self.page.locator("button[aria-label*='More']").first

            if btn.is_visible():
                btn.scroll_into_view_if_needed()
                btn.click()
                self.page.wait_for_timeout(1000)
                return True

        except:
            pass

        # fallback: try all buttons
        buttons = self.page.locator("button")

        for i in range(buttons.count()):
            b = buttons.nth(i)

            try:
                if not b.is_visible():
                    continue

                text = (b.inner_text() or "").lower()
                aria = (b.get_attribute("aria-label") or "").lower()

                if "more" in text or "more" in aria:
                    b.click()
                    self.page.wait_for_timeout(1000)
                    return True

            except:
                continue

        return False

        
    def _click_save_pdf(self):
        """
        Use Playwright's text-based locator instead of manual DOM scanning
        """

        try:
            # wait for dropdown to stabilize
            self.page.wait_for_timeout(1500)

            # 🔥 direct text locator (Playwright engine)
            option = self.page.locator("text=Save to PDF").first

            # wait until visible
            option.wait_for(state="visible", timeout=5000)

            # scroll into view (important)
            option.scroll_into_view_if_needed()

            # force click (LinkedIn overlays sometimes block)
            option.click(force=True)

            self.page.wait_for_timeout(2000)

            return True

        except Exception as e:
            return False
    

    def download_resume(self, file_name: str):
        logger.info(f"Starting resume download for {file_name}")

        try:
            clicked = self._click_more_actions()

            if not clicked:
                logger.warning(f"{file_name} → 'More actions' not found (SKIPPED)")
                return None

            # 🔥 START download listener BEFORE clicking PDF
            with self.page.expect_download(timeout=15000) as download_info:

                saved = self._click_save_pdf()

                if not saved:
                    logger.warning(f"{file_name} → 'Save to PDF' not available (SKIPPED)")
                    return None

            download = download_info.value

            # 🔥 DEFINE SAVE PATH
            save_path = f"data/resumes/{file_name}.pdf"

            # SAVE file
            download.save_as(save_path)

            logger.success(f"{file_name} → Saved to {save_path}")

            return save_path

        except Exception as e:
            logger.error(f"{file_name} → Download failed: {e}")
            return None
