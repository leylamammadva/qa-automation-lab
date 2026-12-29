from playwright.sync_api import Page, expect


def test_customer_can_place_order(page: Page, base_url: str) -> None:
    page.goto(base_url)
    page.get_by_label("Product").select_option("notebook")
    page.get_by_label("Quantity").fill("3")
    page.get_by_role("button", name="Place order").click()

    status = page.get_by_role("status")
    expect(status).to_contain_text("Order received")
    expect(status).to_contain_text("$25.50")


def test_product_catalog_loads_before_checkout(page: Page, base_url: str) -> None:
    page.goto(base_url)

    product = page.get_by_label("Product")
    expect(product).to_have_value("mug")
    expect(product.locator("option")).to_have_count(3)
