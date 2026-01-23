# This script tests the contact form
import pytest
from classes.contact import ContactPage

# Test function
def test_contact_form(driver):
# Test data
    writer="Tawanda Mutasa"
    mail="towermutasa@gmail.com"
    web="https://thefoolsays.wordpress.com"
    message="My name is Tawanda. I am testing if this form submission can be automated."

# Create instance of the ContactPage class
    contact = ContactPage(driver)

# Submit data
    contact.submit(writer, mail, web, message)

# Confirm if the form was submitted
    assert "Thank you for your response" in driver.page_source