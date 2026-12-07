"""Ambil screenshot aplikasi Flask untuk lampiran laporan (Playwright + Edge)."""
import os
import pathlib
import sys

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:5000"
OUT = pathlib.Path(__file__).resolve().parent / "docs" / "screenshots"
OUT.mkdir(parents=True, exist_ok=True)


def shot(page, name):
    path = OUT / name
    page.screenshot(path=str(path), full_page=True)
    print("saved:", path)


with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge", headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 900})

    page.goto(BASE + "/", wait_until="load")
    shot(page, "01_home.png")

    page.goto(BASE + "/login", wait_until="load")
    shot(page, "02_login_form.png")

    # POST dengan field kosong -> route me-render ulang login.html + pesan error
    page.fill("#username", "")
    page.fill("#password", "")
    page.click("button[type=submit]")
    page.wait_for_load_state("load")
    shot(page, "03_login_error.png")
    print("URL setelah POST kosong:", page.url, "| status:", page.evaluate("document.title"))

    # POST valid -> redirect ke /welcome?name=...
    page.goto(BASE + "/login", wait_until="load")
    page.fill("#username", "Arya")
    page.fill("#password", "rahasia123")
    page.click("button[type=submit]")
    page.wait_for_load_state("load")
    shot(page, "04_welcome_setelah_login.png")
    print("URL setelah login:", page.url)

    page.goto(BASE + "/books", wait_until="load")
    shot(page, "05_books.png")

    browser.close()

print("selesai")