# Test subscribing
import pytest
from classes.static import Static

# Test function
def test_subscribe(driver):
# web page to test
    page = "https://thefoolsays.wordpress.com/"
# email address to subscribe
    text = "towermutasa@gmail.com"

# Create instance of Static
    join = Static(driver)

# Add test data
    join.subscribe(page, text)

    assert True