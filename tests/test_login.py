from playwright.sync_api import Page, expect

def test_valid_login(page:Page):
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button",name="Login").click()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    # The Products title confirms the login worked
    expect(page.get_by_text("Products", exact=True)).to_be_visible()

