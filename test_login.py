from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"
INVENTORY_URL = BASE_URL + "inventory.html"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


def field(page: Page, name: str):
    return page.locator(f'[data-test="{name}"]')


def login(page: Page, password: str = PASSWORD) -> None:
    page.goto(BASE_URL, wait_until="domcontentloaded")
    field(page, "username").fill(USERNAME)
    field(page, "password").fill(password)
    field(page, "login-button").click()


def add_backpack(page: Page) -> None:
    expect(field(page, "inventory-container")).to_be_visible()
    field(page, "add-to-cart-sauce-labs-backpack").click()
    expect(field(page, "shopping-cart-badge")).to_have_text("1")


def test_login_page_is_displayed(page: Page):
    page.goto(BASE_URL, wait_until="domcontentloaded")
    for name in ("username", "password", "login-button"):
        expect(field(page, name)).to_be_visible()


def test_successful_login(page: Page):
    login(page)
    expect(page).to_have_url(BASE_URL + "incorrect.html")
    expect(field(page, "inventory-container")).to_be_visible()


def test_add_product_to_cart(page: Page):
    login(page)
    add_backpack(page)


def test_product_is_displayed_in_cart(page: Page):
    login(page)
    add_backpack(page)
    field(page, "shopping-cart-link").click()
    expect(page).to_have_url(BASE_URL + "cart.html")
    cart = field(page, "cart-list")
    expect(cart).to_be_visible()
    names = cart.locator('[data-test="inventory-item-name"]')
    expect(names).to_have_text(["Sauce Labs Backpack"])


def test_login_with_invalid_password(page: Page):
    login(page, "wrong_password")
    error = field(page, "error")
    expect(error).to_be_visible()
    expect(error).to_contain_text("Username and password do not match")
    expect(page).to_have_url(BASE_URL)
