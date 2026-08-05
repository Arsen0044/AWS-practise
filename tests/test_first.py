import re
from playwright.sync_api import Page, expect


# def test_flask_app(page: Page):
#     # page.goto("https://www.saucedemo.com/inventory.html")
#     #
#     # expect(page).to_have_title(re.compile("Swag Labs"))
#     page.goto(os.getenv("BASE_URL", "http://localhost:8080"))
#
#     page.locator("input").fill("gdfgdfg")
#     page.locator("button").click()
#
#     expect(page.get_by_text("gdfgdfg")).to_be_visible()

def test_has_title(page: Page):
    page.goto("https://www.saucedemo.com/inventory.html")

    expect(page).to_have_title(re.compile("Swag Labs"))

def test_get_started_link(page: Page):
    page.goto("https://www.saucedemo.com/inventory.html")

    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    page.locator('[data-test="add-to-cart-sauce-labs-bike-light"]').click()
    page.locator('[data-test="shopping-cart-link"]').click()

# @pytest.mark.skip
# def test_mock_books_on_demoqa(page: Page):
#     def mock_books_api(route: Route):
#         route.fulfill(
#             status=200,
#             json={
#                 "books": [
#                     {
#                         "isbn": "9781449325862",
#                         "title": "Arsen's Python Automation Guide",
#                         "subTitle": "Mastering Playwright",
#                         "author": "Arsen Mydzyn",
#                         "publish_date": "2026-08-03T00:00:00.000Z",
#                         "publisher": "QA Press",
#                         "pages": 404,
#                         "description": "How to mock APIs like a pro.",
#                         "website": "https://linkedin.com/in/arsen-mydzyn"
#                     }
#                 ]
#             }
#         )
#
#     page.route("**/BookStore/v1/Books", mock_books_api)
#
#     page.goto("https://demoqa.com/books")
#
#     expect(page.get_by_text("Arsen's Python Automation Guide")).to_be_visible()
#     expect(page.get_by_text("QA Press")).to_be_visible()





