# Test if links can be clicked
import pytest
from classes.static import Static

# Testing function
def test_links(driver):
# Define the web page to be tested
    page = "https://thefoolsays.wordpress.com/"
# Define the text to find
    text = "The Ballad of Songbirds and Snakes, a Hunger Games novel by Suzanne Collins, Book Review"

# Create instance of Static
    link = Static(driver)

# Add test data
    link.links(page, text)

# Check if clicking the link has passed
    assert "Songbirds and Snakes" in driver.title