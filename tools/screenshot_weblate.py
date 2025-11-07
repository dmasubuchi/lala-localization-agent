#!/usr/bin/env python3
"""
Weblate Screenshot Automation using Playwright

Automatically captures screenshots of Weblate UI for documentation and papers.
"""

import sys
from pathlib import Path
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout
import time


def wait_for_weblate(page, url="http://localhost:8080", max_wait=30):
    """Wait for Weblate to be accessible."""
    print(f"🔍 Waiting for Weblate at {url}...")
    start = time.time()

    while time.time() - start < max_wait:
        try:
            page.goto(url, timeout=5000)
            if "Weblate" in page.title():
                print("✅ Weblate is ready!")
                return True
        except Exception as e:
            time.sleep(2)
            continue

    print(f"❌ Weblate not accessible after {max_wait}s")
    return False


def login_weblate(page, username="admin", password="admin"):
    """Login to Weblate."""
    print(f"🔐 Logging in as {username}...")

    try:
        # Click login button (if not already logged in)
        if page.locator("text=Sign in").is_visible(timeout=2000):
            page.click("text=Sign in")
            page.fill('input[name="username"]', username)
            page.fill('input[name="password"]', password)
            page.click('button[type="submit"]')
            page.wait_for_load_state("networkidle")
            print("✅ Logged in successfully")
        else:
            print("✅ Already logged in")
        return True
    except Exception as e:
        print(f"⚠️ Login attempt: {e}")
        return True  # Continue anyway


def capture_screenshots(output_dir):
    """Capture all required screenshots."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    screenshots = []

    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1920, "height": 1080})
        page = context.new_page()

        # Wait for Weblate to be ready
        if not wait_for_weblate(page):
            print("❌ Cannot connect to Weblate. Make sure docker-compose is running.")
            browser.close()
            return []

        # Login
        login_weblate(page)

        # Screenshot 1: Dashboard
        print("\n📸 Screenshot 1: Dashboard")
        try:
            page.goto("http://localhost:8080/", wait_until="networkidle")
            time.sleep(1)
            screenshot_path = output_dir / "01_dashboard.png"
            page.screenshot(path=str(screenshot_path), full_page=True)
            screenshots.append(screenshot_path)
            print(f"   ✅ Saved: {screenshot_path}")
        except Exception as e:
            print(f"   ⚠️ Error: {e}")

        # Screenshot 2: Project List
        print("\n📸 Screenshot 2: Projects")
        try:
            page.goto("http://localhost:8080/projects/", wait_until="networkidle")
            time.sleep(1)
            screenshot_path = output_dir / "02_projects.png"
            page.screenshot(path=str(screenshot_path), full_page=True)
            screenshots.append(screenshot_path)
            print(f"   ✅ Saved: {screenshot_path}")
        except Exception as e:
            print(f"   ⚠️ Error: {e}")

        # Screenshot 3: Languages
        print("\n📸 Screenshot 3: Languages")
        try:
            page.goto("http://localhost:8080/languages/", wait_until="networkidle")
            time.sleep(1)
            screenshot_path = output_dir / "03_languages.png"
            page.screenshot(path=str(screenshot_path), full_page=True)
            screenshots.append(screenshot_path)
            print(f"   ✅ Saved: {screenshot_path}")
        except Exception as e:
            print(f"   ⚠️ Error: {e}")

        # Screenshot 4: Translation Interface (if project exists)
        print("\n📸 Screenshot 4: Translation Interface")
        try:
            # Try to find any translation component
            page.goto("http://localhost:8080/projects/", wait_until="networkidle")

            # Check if any project exists
            if page.locator(".project-name").count() > 0:
                page.locator(".project-name").first.click()
                page.wait_for_load_state("networkidle")
                time.sleep(1)
                screenshot_path = output_dir / "04_translation_interface.png"
                page.screenshot(path=str(screenshot_path), full_page=True)
                screenshots.append(screenshot_path)
                print(f"   ✅ Saved: {screenshot_path}")
            else:
                print("   ⚠️ No projects found, skipping")
        except Exception as e:
            print(f"   ⚠️ Error: {e}")

        # Screenshot 5: Settings/Admin
        print("\n📸 Screenshot 5: Admin Settings")
        try:
            page.goto("http://localhost:8080/admin/", wait_until="networkidle")
            time.sleep(1)
            screenshot_path = output_dir / "05_admin.png"
            page.screenshot(path=str(screenshot_path), full_page=True)
            screenshots.append(screenshot_path)
            print(f"   ✅ Saved: {screenshot_path}")
        except Exception as e:
            print(f"   ⚠️ Error: {e}")

        browser.close()

    return screenshots


def main():
    """Main entry point."""
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    output_dir = project_root / "docs" / "demo" / "screenshots"

    print("=" * 60)
    print("📷 LALA Weblate Screenshot Automation")
    print("=" * 60)
    print(f"Output directory: {output_dir}\n")

    screenshots = capture_screenshots(output_dir)

    print("\n" + "=" * 60)
    print(f"✅ Captured {len(screenshots)} screenshots")
    print("=" * 60)

    if screenshots:
        print("\n📁 Screenshot files:")
        for path in screenshots:
            print(f"   - {path.name}")
        print(f"\n💡 Next: Use these screenshots in your paper and documentation")
        return 0
    else:
        print("\n⚠️ No screenshots captured. Please check Weblate is running:")
        print("   docker-compose up -d")
        return 1


if __name__ == "__main__":
    sys.exit(main())
