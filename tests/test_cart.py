from playwright.sync_api import Page,expect

def login (page:Page):
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button",name="Login").click()

def test_add_item_to_cart(page:Page):
    login(page)
    item= page.locator(".inventory_item").filter(has_text="Sauce Labs Onesie")
    item.get_by_role("button",name="Add to cart").click()

    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

def test_remove_item_from_cart(page:Page):
    login(page)
    item= page.locator(".inventory_item").filter(has_text="Sauce Labs Onesie")
    item.get_by_role("button",name="Add to cart").click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")
    page.locator(".shopping_cart_link").click()
    page.get_by_role("button",name="remove").click()
    expect(page.locator(".shopping_cart_badge")).not_to_be_visible()
        