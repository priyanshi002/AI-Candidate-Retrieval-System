from portfolio_pipeline.scraping.browser_manager import BrowserManager
from portfolio_pipeline.scraping.profile_navigator import ProfileNavigator
from portfolio_pipeline.scraping.resume_downloader import ResumeDownloader


def main():
    manager = BrowserManager(headless=False)
    page = manager.start()

    navigator = ProfileNavigator(page, manager)
    downloader = ResumeDownloader(page)

    url = "https://www.linkedin.com/in/gg2gg/"

    success = navigator.open_profile(url)

    if success:
        file_path = downloader.download_resume("test_profile")
        print("Downloaded file:", file_path)
    else:
        print("Navigation failed")

    input("Press Enter to close browser...")
    manager.close()


if __name__ == "__main__":
    main()