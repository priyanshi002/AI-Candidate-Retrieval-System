from pathlib import Path
import time

from portfolio_pipeline.scraping.browser_manager import BrowserManager
from portfolio_pipeline.scraping.profile_navigator import ProfileNavigator
from portfolio_pipeline.scraping.resume_downloader import ResumeDownloader
from portfolio_pipeline.ingestion.excel_reader import ExcelReader
from portfolio_pipeline.utils.file_utils import FileNameGenerator
from portfolio_pipeline.utils.logger import get_logger
from portfolio_pipeline.utils.status_manager import StatusManager


def main():
    logger = get_logger()

    # 🔥 Start browser
    manager = BrowserManager(headless=False)
    page = manager.start()

    navigator = ProfileNavigator(page, manager)
    downloader = ResumeDownloader(page)

    # 🔥 Read Excel
    reader = ExcelReader("data/input/input.xlsx")
    records = reader.read_data()

    # 🔥 Utilities
    name_generator = FileNameGenerator()
    status_manager = StatusManager()

    logger.info(f"Total profiles: {len(records)}")

    for i, record in enumerate(records):
        logger.info(f"Processing {i+1}/{len(records)}")

        url = record["Linkedin ID"]
        excel_name = record["Full Name"]

        # 🔥 Generate filename
        file_name = name_generator.generate(excel_name)
        file_path = Path(f"data/resumes/{file_name}.pdf")

        # =========================================================
        # 🔥 PRIMARY SOURCE OF TRUTH → FILE EXISTS
        # =========================================================
        if file_path.exists():
            logger.info(f"{file_name} → already processed (SKIPPED)")

            # sync status.json if needed
            status = status_manager.get(file_name)
            if not status or status.get("status") != "success":
                status_manager.mark_success(file_name)

            continue

        # =========================================================
        # 🔥 SECONDARY → STATUS CHECK
        # =========================================================
        status = status_manager.get(file_name)

        if status and status.get("status") == "failed" and status.get("attempts", 0) >= 3:
            logger.warning(f"{file_name} → failed multiple times (SKIPPED)")
            continue

        logger.info(f"{file_name} → processing")

        # 🔥 Reset page to avoid redirect/state issues
        page.goto("about:blank")

        # 🔥 Open profile
        success = navigator.open_profile(url)

        if not success:
            logger.error(f"{file_name} → navigation failed")
            status_manager.mark_failure(file_name, "Navigation failed")
            continue

        # 🔥 Download resume
        result = downloader.download_resume(file_name)

        if result:
            status_manager.mark_success(file_name)
        else:
            status_manager.mark_failure(file_name, "Download failed")

        # 🔥 Rate limiting (human-like)
        time.sleep(5)

    input("Press Enter to close browser...")
    manager.close()


if __name__ == "__main__":
    main()